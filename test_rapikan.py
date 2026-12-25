import os
import tempfile
import unittest

from rapikan import categorize, organize_folder, undo_last


class TestRapikan(unittest.TestCase):
    def test_categorize(self):
        self.assertEqual(categorize("foto.PNG"), "Gambar")
        self.assertEqual(categorize("laporan.pdf"), "Dokumen")
        self.assertEqual(categorize("backup.zip"), "Arsip")
        self.assertEqual(categorize("aneh.xyz"), "Lainnya")

    def test_dry_run_organize_and_undo(self):
        with tempfile.TemporaryDirectory() as tmp:
            f1 = os.path.join(tmp, "foto.jpg")
            f2 = os.path.join(tmp, "dokumen.pdf")
            open(f1, "w").close()
            open(f2, "w").close()

            # Dry-run tidak memindahkan file
            plan = organize_folder(tmp, dry_run=True)
            self.assertEqual(len(plan), 2)
            self.assertTrue(os.path.exists(f1))
            self.assertTrue(os.path.exists(f2))

            # Eksekusi nyata
            moved = organize_folder(tmp, dry_run=False)
            self.assertEqual(len(moved), 2)
            self.assertFalse(os.path.exists(f1))
            self.assertTrue(os.path.exists(os.path.join(tmp, "Gambar", "foto.jpg")))
            self.assertTrue(os.path.exists(os.path.join(tmp, "Dokumen", "dokumen.pdf")))

            # Undo mengembalikan file ke posisi semula
            reverted = undo_last(tmp)
            self.assertEqual(len(reverted), 2)
            self.assertTrue(os.path.exists(f1))
            self.assertTrue(os.path.exists(f2))


if __name__ == "__main__":
    unittest.main()
