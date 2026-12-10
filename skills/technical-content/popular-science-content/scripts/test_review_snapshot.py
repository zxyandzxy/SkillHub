import json
from pathlib import Path
import tempfile
import unittest

from review_snapshot import create_snapshot, verify_snapshot


class ReviewSnapshotTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="popular-science-review-")
        self.addCleanup(self.temporary.cleanup)
        self.workspace = Path(self.temporary.name)
        self.root = self.workspace / "bundle"
        self.root.mkdir()
        self.content = self.root / "中文成品.html"
        self.content.write_text("<p>中文模板检查夹具</p>", encoding="utf-8")
        self.manifest = self.workspace / "review.json"

    def test_snapshot_verifies_same_files_after_move_and_does_not_record_approval(self):
        digest = create_snapshot(self.root, self.manifest)
        moved = self.workspace / "copied-location"
        self.root.rename(moved)
        self.assertEqual(verify_snapshot(moved, self.manifest), digest)
        self.assertEqual(set(json.loads(self.manifest.read_text(encoding="utf-8"))), {"schema_version", "bundle_sha256", "files"})

    def test_modified_media_invalidates_reviewed_version(self):
        media = self.root / "video.mp4"
        media.write_bytes(b"first-version")
        create_snapshot(self.root, self.manifest)
        media.write_bytes(b"newer-version")
        with self.assertRaisesRegex(ValueError, "文件已变化"):
            verify_snapshot(self.root, self.manifest)

    def test_added_and_missing_files_invalidate_snapshot(self):
        create_snapshot(self.root, self.manifest)
        extra = self.root / "extra.txt"
        extra.write_text("late addition", encoding="utf-8")
        with self.assertRaises(ValueError):
            verify_snapshot(self.root, self.manifest)
        extra.unlink()
        self.content.unlink()
        (self.root / "different.html").write_text("replacement", encoding="utf-8")
        with self.assertRaises(ValueError):
            verify_snapshot(self.root, self.manifest)

    def test_changed_manifest_digest_is_rejected(self):
        create_snapshot(self.root, self.manifest)
        data = json.loads(self.manifest.read_text(encoding="utf-8"))
        data["bundle_sha256"] = "0" * 64
        self.manifest.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaises(ValueError):
            verify_snapshot(self.root, self.manifest)

    def test_new_valid_snapshot_cannot_reuse_old_approval_digest(self):
        approved = create_snapshot(self.root, self.manifest)
        self.content.write_text("new content", encoding="utf-8")
        replacement = self.workspace / "replacement.json"
        create_snapshot(self.root, replacement)
        with self.assertRaisesRegex(ValueError, "人工批准"):
            verify_snapshot(self.root, replacement, approved)

    def test_overwrite_and_self_inclusion_are_rejected(self):
        create_snapshot(self.root, self.manifest)
        with self.assertRaises(FileExistsError):
            create_snapshot(self.root, self.manifest)
        with self.assertRaisesRegex(ValueError, "目录外"):
            create_snapshot(self.root, self.root / "review.json")

    def test_links_are_rejected(self):
        try:
            (self.root / "linked.html").symlink_to(self.content)
        except OSError:
            self.skipTest("local account cannot create symbolic links")
        with self.assertRaisesRegex(ValueError, "链接"):
            create_snapshot(self.root, self.manifest)


if __name__ == "__main__":
    unittest.main()
