# rapikan

Perapi folder unduhan berbasis Python standar yang mengelompokkan file menurut jenisnya, lengkap dengan mode **dry-run** dan **undo**.

## Fitur
- Mengelompokkan file ke subfolder `Gambar`, `Dokumen`, `Video`, `Audio`, `Arsip`, `Kode`, dan `Lainnya`.
- Mode `--dry-run` untuk melihat rencana perpindahan tanpa mengubah file.
- Fitur `--undo` untuk mengembalikan file ke posisi semula berdasarkan `.rapikan_log.json`.

## Cara Instal
Pastikan Python 3.9+ sudah terpasang.

```bash
cd 13-rapikan
```

## Contoh Pakai
```bash
python rapikan.py ~/Downloads --dry-run
python rapikan.py ~/Downloads
python rapikan.py ~/Downloads --undo
```

Menjalankan unit test:
```bash
python -m unittest -v
```
