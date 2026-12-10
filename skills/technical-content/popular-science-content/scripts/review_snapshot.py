#!/usr/bin/env python3
"""固定和核对人工送审文件；不评判内容、不生成批准，不执行网络或 Git 操作。"""
import argparse
import hashlib
import json
from pathlib import Path
import stat


def linked(path):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return False
    return stat.S_ISLNK(info.st_mode) or bool(getattr(info, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0))


def bundle_root(value):
    root = Path(value).absolute()
    if linked(root) or not root.is_dir():
        raise ValueError("送审根必须是实际目录，不能是链接")
    return root.resolve()


def collect(root):
    files = {}
    def visit(directory):
        for path in sorted(directory.iterdir()):
            if linked(path):
                raise ValueError("送审目录不接受链接：" + str(path.relative_to(root)))
            if path.is_dir():
                visit(path)
                continue
            if not path.is_file():
                raise ValueError("送审目录只接受普通文件")
            before = path.stat()
            hasher = hashlib.sha256()
            with path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    hasher.update(chunk)
            digest = hasher.hexdigest()
            after = path.stat()
            if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
                raise ValueError("生成快照时文件发生变化")
            files[path.relative_to(root).as_posix()] = {"sha256": digest, "size": after.st_size}
    visit(root)
    if not files:
        raise ValueError("送审目录为空")
    return files


def signature(files):
    content = json.dumps(files, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(content).hexdigest()


def create_snapshot(root, output):
    root = bundle_root(root)
    output = Path(output).absolute()
    # 清单不进入自身扫描范围，已有快照拒绝覆盖。
    if linked(output) or output.resolve().is_relative_to(root):
        raise ValueError("快照输出必须在送审目录外，且不能是链接")
    files = collect(root)
    manifest = {"schema_version": 1, "bundle_sha256": signature(files), "files": files}
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8") as stream:
        json.dump(manifest, stream, ensure_ascii=False, sort_keys=True, indent=2)
        stream.write("\n")
    return manifest["bundle_sha256"]


def verify_snapshot(root, manifest_file, expected_digest=None):
    root = bundle_root(root)
    manifest = json.loads(Path(manifest_file).read_text(encoding="utf-8"))
    if not isinstance(manifest, dict) or set(manifest) != {"schema_version", "bundle_sha256", "files"} or manifest["schema_version"] != 1:
        raise ValueError("送审快照格式不正确")
    if expected_digest is not None and manifest["bundle_sha256"] != expected_digest:
        raise ValueError("快照与本次人工批准所对应的摘要不一致")
    actual = collect(root)
    if actual != manifest["files"] or signature(actual) != manifest["bundle_sha256"]:
        raise ValueError("送审文件已变化，旧审核结论不能用于此成品")
    return manifest["bundle_sha256"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    create = commands.add_parser("create")
    create.add_argument("--root", type=Path, required=True)
    create.add_argument("--output", type=Path, required=True)
    verify = commands.add_parser("verify")
    verify.add_argument("--root", type=Path, required=True)
    verify.add_argument("--manifest", type=Path, required=True)
    verify.add_argument("--expected-digest", help="收录前填写人批准的原始整体 SHA-256；不验证审核人身份")
    args = parser.parse_args()
    try:
        result = create_snapshot(args.root, args.output) if args.command == "create" else verify_snapshot(args.root, args.manifest, args.expected_digest)
        print(result)
    except (OSError, ValueError) as error:
        parser.exit(1, "送审快照失败：" + str(error) + "\n")


if __name__ == "__main__":
    main()
