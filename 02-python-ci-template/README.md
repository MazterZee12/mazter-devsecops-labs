# 02 — Python CI Template

Status: **Selesai**

Template Continuous Integration (CI) untuk project Python memakai GitHub Actions. Setiap push atau pull request yang mengubah folder lab ini akan otomatis menjalankan lint dan test di beberapa versi Python, jadi kode yang rusak ketahuan sebelum digabung.

## Masalah yang diselesaikan

Di tim, kode yang belum dites bisa masuk ke branch utama dan merusak pekerjaan orang lain. CI menjalankan pemeriksaan yang sama secara otomatis setiap ada perubahan, tanpa bergantung pada ingatan developer untuk menjalankan test manual.

## Cara kerja

Workflow ada di `.github/workflows/python-ci.yml` di root repo:

1. Terpicu saat push/pull request mengubah `02-python-ci-template/**`, atau dijalankan manual lewat `workflow_dispatch`.
2. Matrix menguji Python 3.11, 3.12, 3.13, dan 3.14 secara paralel.
3. Setiap job memasang dependensi dari `requirements-dev.txt`.
4. Ruff memeriksa kualitas kode (`python -m ruff check .`).
5. Pytest menjalankan test (`python -m pytest -q`).

Modul contoh `src/calculator.py` dan test-nya di `tests/test_calculator.py` hanya alat bukti bahwa pipeline benar-benar menguji kode. Untuk memakai template ini di project lain, ganti folder `src/` dan `tests/` dengan kode project tersebut dan sesuaikan `working-directory` serta path pemicu workflow.

## Menjalankan dari nol (lokal)

Butuh Python 3.11+ dan Git.

```powershell
cd 02-python-ci-template
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m pytest -q
```

Hasil yang diharapkan: Ruff `All checks passed!` dan Pytest `5 passed`.

## Bukti hasil

- [x] Test lokal lolos: Ruff `All checks passed!`, Pytest `5 passed`.
- [x] Workflow GitHub Actions hijau (Python CI #1, commit `cc0a029`).
- [x] Uji kegagalan: test sengaja dibuat gagal, CI merah (Python CI #2, commit `ded71b7`), lalu diperbaiki dan hijau lagi (Python CI #3, commit `488f88c`).

### Screenshot bukti

Test lokal lolos:

![Test lokal lolos](assets/bukti-test-lokal.png)

Siklus CI hijau, merah saat test sengaja dirusak, lalu hijau lagi setelah diperbaiki:

![CI hijau merah hijau](assets/bukti-ci-hijau-merah-hijau.png)

## Keputusan dan trade-off

- Matrix empat versi Python: lebih lambat daripada satu versi, tetapi membuktikan kode jalan di versi lama dan baru.
- Workflow hanya terpicu oleh perubahan folder lab ini, supaya lab lain tidak ikut menjalankan CI Python.
- `permissions: contents: read` — workflow hanya bisa membaca repo, tidak bisa menulis. Prinsip hak akses minimum.

## Pelajaran

1. CI otomatis lebih baik karena setiap ada perubahan kode langsung di-test otomatis, jadi tidak perlu test manual terus dan kesalahan bisa cepat diketahui.
2. Uji test sengaja dirusak membuktikan bahwa sistem test bisa mendeteksi kesalahan dan tidak asal menyatakan berhasil.
3. Aku akan cek dulu penyebab CI merah, perbaiki error, lalu jalankan test ulang sampai berhasil sebelum melakukan merge.
