# ASAR Extractor

Tool simpel buat bongkar file `.asar` aplikasi Electron. Berguna kalau mau liat source code pelakunya (JS, HTML, CSS) tanpa ribet install `npm` atau package `asar` yang berat.

## Cara Pake

### 1. Cara Gampang (Interactive)
Tinggal jalanin scriptnya, terus ikutin instruksinya:
```bash
python extract_asar.py
```
Nanti bakal ditanya:
*   **Path file .asar:** Tarik aja filenya (drag-drop) ke terminal.
*   **Folder tujuan:** Ketik nama folder atau Enter aja buat pake folder default `unpacked_app`.

### 2. Cara Pro (CLI)
Kalau males nunggu ditanya-tanya:
```bash
python extract_asar.py -i "lokasi/file.asar" -o "folder_hasil"
```

## Butuh Apa?
Cuma butuh **Python 3**. Nggak perlu install library macem-macem lewat `pip`, semuanya pake library bawaan.

## Note
Script ini cuma buat **ekstrak**. Kalau kodenya di-minify (jadi satu baris panjang) atau di-obfuscate (nama variabel jadi aneh), script ini nggak bakal benerin itu—dia cuma ngeluarin apa adanya dari dalem arsip.
