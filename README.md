# RobotLang Interpreter (Tkinter)

RobotLang adalah bahasa mini sederhana untuk menggerakkan robot pada papan grid melalui antarmuka grafis (Tkinter). Proyek ini menyediakan GUI untuk menulis perintah, menjalankannya, dan melihat robot bergerak secara interaktif.

## Fitur
- Grid 5x5 dengan ikon robot 🤖
- Perintah gerak dasar: maju/mundur, belok kiri/kanan
- Perintah dialog: say "teks"
- Lihat posisi saat ini: position
- Ulangi blok perintah: repeat n [ ... ; ... ]
- Tombol Reset untuk mengembalikan posisi dan arah robot
- Antarmuka sederhana dengan jeda animasi agar pergerakan terlihat

## Struktur Proyek
- main.py — titik masuk aplikasi (menjalankan GUI)
- robotlang/gui.py — antarmuka pengguna berbasis Tkinter
- robotlang/interpreter.py — interpreter perintah RobotLang
- robotlang/commands.py — implementasi aksi robot di kanvas

## Prasyarat
- Python 3.8+ (Tkinter sudah tersedia di Windows dan macOS bawaan instalasi Python resmi. Di Linux/WSL, Anda mungkin perlu memasang paket tk, misalnya: `sudo apt-get install python3-tk`)

Tidak ada dependensi pihak ketiga tambahan.

## Cara Menjalankan
1. Pastikan Python sudah terpasang dan dapat dipanggil di terminal.
2. Jalankan aplikasi:
   - Windows:
     - `py -3 main.py`
     - atau: `python main.py`
   - macOS/Linux:
     - `python3 main.py`
3. Jendela GUI akan terbuka. Tulis perintah di kotak teks, lalu klik tombol "Run". Gunakan tombol "Reset" untuk mengulang dari awal.

## Bahasa Perintah
Setiap baris berisi satu perintah.

Perintah yang tersedia:
- `move forward` — maju satu sel
- `move backward` — mundur satu sel
- `turn left` — putar kiri 90°
- `turn right` — putar kanan 90°
- `say "Teks apa saja"` — munculkan dialog pesan
- `position` — tampilkan posisi dan arah robot saat ini
- `reset` — kembalikan robot ke (0,0) menghadap NORTH
- `repeat n [ cmd1; cmd2; ... ]` — ulangi blok perintah di dalam tanda kurung siku sebanyak n kali. Pisahkan tiap perintah dengan tanda titik koma.

Catatan:
- Koordinat awal robot adalah `(0, 0)`, menghadap `NORTH`. Papan berukuran `5x5`. Robot tidak bisa melampaui batas papan.
- Di dalam `repeat`, perintah diproses dari kiri ke kanan, dipisahkan oleh tanda titik koma `;`.

## Contoh
Contoh perintah dasar:

```
move forward
turn right
say "Halo"
```

Contoh dengan pengulangan:

```
repeat 3 [ move forward; turn right ]
```

Contoh lebih kompleks (multi-baris):

```
repeat 2 [ move forward; move forward; turn left ]
move backward
position
```

## Arsitektur Singkat
- `main.py`: membuat jendela Tkinter dan memuat `RobotLangGUI`.
- `robotlang/gui.py`: membangun kanvas, area input, tombol Run/Reset, dan menjalankan perintah di thread terpisah agar GUI tetap responsif.
- `robotlang/interpreter.py`: memetakan string perintah ke aksi, termasuk parsing `say "..."` dengan regex dan `repeat n [ ... ]`.
- `robotlang/commands.py`: menggambar grid dan robot pada Canvas, serta menggerakkannya sesuai arah.

## Tips Pengembangan
- Menambah perintah baru:
  1. Tambahkan metode aksi pada `RobotActions` di `robotlang/commands.py`.
  2. Daftarkan pemetaan string perintah ke aksi tersebut di `RobotLangInterpreter.execute_command` di `robotlang/interpreter.py`.
  3. Tambahkan contoh dan bantuan teks di `robotlang/gui.py` bila perlu.
- Mengubah ukuran grid:
  - Ubah parameter `grid_size` atau `cell_size` saat membuat `RobotActions` di `robotlang/interpreter.py` atau sesuaikan konstruktor di `robotlang/commands.py`.

## Lisensi
Belum ditentukan. Gunakan secara bebas untuk keperluan belajar.