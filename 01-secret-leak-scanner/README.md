# 01 — Secret Leak Scanner

Status: **Selesai** — sesi 1 selesai 22 Desember 2026; uji secret dummy sesi 2 terbukti ditolak dan scanner diterapkan ke repo SecureEdge pada 23 Desember 2026.

## Masalah

API key, token, atau password bisa tidak sengaja ikut ter-commit ke Git. Sekali ter-push ke repo publik, secret itu harus dianggap bocor dan dirotasi — menghapusnya dari commit berikutnya saja tidak cukup, karena riwayat Git masih menyimpannya.

Lab ini memasang penjaga otomatis di laptop: setiap `git commit` discan dulu, dan commit ditolak kalau ada pola secret di perubahan yang di-stage.

## Tools

- **pre-commit 4.7.0** — menjalankan hook sebelum commit dibuat
- **gitleaks v8.30.1** — scanner secret-nya, dijalankan sebagai hook resmi dari repo `gitleaks/gitleaks`
- Python 3.14.10, Git 2.56.1 (Windows)

Binary gitleaks tidak diinstall terpisah; pre-commit membangunnya otomatis dari konfigurasi. Jadi commit tidak tergantung Docker Desktop sedang jalan atau tidak.

## Cara kerja

1. File `.pre-commit-config.yaml` di root repo menunjuk hook `gitleaks` versi `v8.30.1`.
2. `pre-commit install` memasang hook itu ke `.git/hooks/pre-commit`.
3. Setiap `git commit`, gitleaks memindai perubahan yang di-stage. Kalau bersih, commit lanjut. Kalau ada pola secret, commit berhenti dan temuan ditampilkan dengan nilai secret disamarkan.

Konfigurasi yang dipakai:

```yaml
repos:
  - repo: https://github.com/gitleaks/gitleaks
    rev: v8.30.1
    hooks:
      - id: gitleaks
```

## Setup dari nol (Windows)

```powershell
cd C:\MazterAI\Projects\mazter-devsecops-labs
py --version
py -m pip install --user pre-commit
py -m pre_commit --version
```

Di laptop saya folder Scripts Python belum ada di PATH, jadi perintah `pre-commit` langsung tidak dikenal. Solusinya pakai `py -m pre_commit` — hasilnya sama, tanpa mengubah PATH.

Simpan `.pre-commit-config.yaml` di root repo (perhatikan titik di depan nama file), lalu:

```powershell
py -m pre_commit install
py -m pre_commit run --all-files
```

Run pertama lebih lama karena pre-commit membangun gitleaks dulu.

## Bukti sesi 1 (22 Desember 2026)

- `py -m pre_commit --version` → `pre-commit 4.7.0`
- Hook terpasang: `pre-commit installed at .git\hooks\pre-commit`
- `py -m pre_commit run --all-files` → gitleaks **Passed**, tidak ada secret ditemukan
- Hook yang sama lolos lagi saat commit konfigurasi dibuat
- Commit konfigurasi ter-push ke `main`: `d07b3b7`

## Bukti sesi 2 (23 Desember 2026)

- Percobaan pertama: token dummy sekuensial `ghp_1234567890ABC...` di `dummy-secret-test.txt` malah **Passed** dan membentuk commit lokal `ac68734`. Pola sekuensial seperti itu tampaknya difilter sebagai contoh/test. Commit lokal tersebut dibatalkan dengan `git reset --hard HEAD~1` dan tidak pernah di-push.
- Percobaan kedua: token dummy acak 36 karakter format GitHub (`ghp_...`, dibuat lokal, bukan token asli) di `app.env` **ditolak saat commit**: `Detect hardcoded secrets...Failed`, RuleID `github-pat`, entropy 4.853056, `leaks found: 1`, nilai secret tampil sebagai `REDACTED`. Screenshot terminal ini bukti utama lab.
- File dummy `app.env` dihapus dari staging dan folder; commit bersih README lab berjalan dengan hook `Passed` dan ter-push sebagai `d7bd35b`.
- Scanner yang sama diterapkan ke repo SecureEdge Lab: config gitleaks v8.30.1 disalin, hook terpasang, `run --all-files` **Passed**, commit `ce35fe9` ter-push ke `main` SecureEdge.
- Pelajaran ditulis dengan kata-kata sendiri dan status lab diubah jadi selesai di README ini dan README utama repo.

### Screenshot bukti

Token dummy acak ditolak saat commit — `Failed`, RuleID `github-pat`, secret ter-redact:

![Secret dummy acak ditolak gitleaks](assets/bukti-secret-dummy-ditolak.png)

Dummy sekuensial yang lolos pada percobaan pertama — batasan scanner terhadap pola contoh/test:

![Dummy sekuensial lolos](assets/bukti-dummy-sekuensial-lolos.png)

Scanner yang sama diterapkan ke repo SecureEdge — scan bersih `Passed`, commit `ce35fe9` ter-push:

![Scanner diterapkan ke SecureEdge](assets/bukti-scanner-secureedge.png)

## Batasan

- Hook hanya memindai perubahan yang di-stage di laptop ini. Clone baru di komputer lain harus menjalankan `pre-commit install` lagi.
- Hook bisa dilewati dengan `git commit --no-verify`, jadi ini penjaga dari ketidaksengajaan, bukan pengaman mutlak.
- Scanner mengenali pola secret yang dikenal; secret dengan format tidak biasa bisa lolos.
- Kalau secret asli pernah ter-push, solusinya rotasi/revoke secret itu, bukan cuma menghapus file-nya.

## Pelajaran

Mencegah sebelum commit lebih baik karena secret tidak masuk ke GitHub. Kalau sudah ter-push, secret tersebut harus dihapus dari repository dan diganti.

Dummy sekuensial bisa lolos karena polanya mudah dikenali sebagai data contoh. Sedangkan dummy acak ditolak karena bentuknya mirip secret asli.

Kalau secret asli terlanjur ter-push, saya akan segera mengganti atau me-revoke secret tersebut, menghapusnya dari repository, lalu memastikan secret baru disimpan dengan aman dan tidak ikut ter-commit.
