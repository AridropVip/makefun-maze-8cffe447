# NOTES — u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447

- Judul usulan: **Padded byte grid, level BFS in place — maze shortest path in Python**
- Repo usulan: `AridropVip/makefun-maze-8cffe447`
- Deadline: 2026-12-21 21:00 WIB. Program tercepat: `main.py`
  (Python 3.13, stdlib saja), baca `/input/<id>.in` (beberapa maze
  dipisah satu baris kosong), tulis satu jawaban per maze ke
  `/output/<id>.out`, cap 1,9 detik/test, maks ±320 ribu sel/test.
- File draft: `main.py`, `README.md`, `NOTES.md`.

## Algoritma

- Tiap maze diterjemahkan `bytes.translate` (kecepatan C): `#` dan LF
  pemisah baris menjadi byte dinding 1, sel terbuka 0. Stride = C+1
  sehingga LF menjaga tepi kiri/kanan — gerakan tidak pernah wrap ke
  baris sebelah; ditambah satu baris dinding di atas dan bawah.
- BFS per level dari S dengan frontier list; sel yang dikunjungi
  ditandai di tempat (diubah jadi 1), E ditandai 2, jadi tidak perlu
  array jarak/set visited. Empat tetangga di-unroll; berhenti saat E
  pertama kali tersentuh (= jarak terpendek), frontier kosong → −1.
- S/E ditemukan dengan `find` (C). Maze 1 baris/1 kolom, tanpa border
  dinding, dan S/E di tepi semuanya tertangani oleh padding + LF.

## Validasi + benchmark (lokal, simulasi /input–/output)

- 206 maze vs referensi BFS lambat (deque + dict jarak): **identik
  persis** — 8 kasus tepi (1×2, 2×1, 2×2 dengan/tanpa dinding,
  koridor 1×30, border dinding, grid terbuka) + 198 maze acak
  1–24×1–24 dengan kepadatan dinding 0/15/35/55%.
- Benchmark maze besar tunggal ±300 ribu sel (termasuk start Python
  lokal 3.12): terbuka 600×500 **0,163**; dinding acak 37% 600×500
  **0,108**; perfect maze 551×551 (jawaban 39.332) **0,108**;
  serpentine 400×800 (jawaban 160.199) **0,132**; pillar lattice
  600×500 **0,126**; tanpa jalan (kolom dinding) 600×500 **0,097**
  detik (min dari 5 run). Kombinasi 4 maze ±330 ribu sel: **0,151**
  detik — jauh di bawah cap 1,9 detik.
- Deterministik, tanpa dependensi/jaringan/secret.

## Hambatan / catatan

- BFS satu arah dipilih di atas bidirectional: tanpa array jarak,
  lebih ramping di koridor/perfect-maze/no-path (bidirectional bisa
  menjelajahi komponen E yang besar); di grid terbuka murni
  bidirectional bisa lebih cepat, tapi selisih referensi di RULES
  kecil (1,62 vs 1,75 detik total) dan versi ini sudah jauh lebih
  ramping per sel.
- Python lokal 3.12, grader 3.13; tidak ada fitur baru yang dipakai.
- Belum push/bundle/submit; menunggu koordinator.
