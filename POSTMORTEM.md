# Blameless Postmortem - Insiden Kegagalan Deployment Manual

## Ringkasan Insiden
Pada simulasi serah-terima aplikasi Sentra dari peran Development ke peran Operations, aplikasi tidak dapat langsung dijalankan di lingkungan Operations. Dokumen serah-terima manual tidak memuat informasi yang dibutuhkan (dependensi, versi Python, kebutuhan virtual environment, struktur folder, port, dan endpoint), sehingga Operations harus memperbaiki lingkungan secara mandiri sampai aplikasi merespons. Insiden ditangani dengan mengganti prosedur serah-terima manual menjadi skrip otomasi `setup.sh` yang dijalankan dengan satu perintah.

## Kronologi (timeline)
| Waktu / Tahap | Kejadian |
|---|---|
| Sebelum serah-terima | Development menulis kode aplikasi (Process Time 20 menit) dan dokumen serah-terima `HANDOVER.md` (Process Time 2 menit) |
| Sebelum serah-terima | Artefak diserahkan dari Development ke Operations melalui email (Process Time 10 menit, Wait Time 10 menit). `requirements.txt` tidak ikut terkirim |
| 20:42:19 | Operations menerima artefak dan mulai mengikuti dokumen; pengukuran Lead Time dimulai |
| 20:45 | Percobaan 1: `python3 src/app.py` gagal dengan pesan `ModuleNotFoundError: No module named 'flask'` |
| 20:45 - 20:59 | Operations memasang `python3-venv`, mengaktifkan virtual environment, lalu memasang Python dan modul Flask secara mandiri (Process Time 5 menit untuk instalasi dan 9 menit untuk perbaikan galat) |
| 20:59:09 | Aplikasi merespons `curl` dengan status `running`; pengukuran Lead Time manual selesai |
| Setelah otomasi | Development menyerahkan paket berisi `setup.sh` dan `requirements.txt` terkunci; Operations menjalankan `./setup.sh` dan aplikasi lulus health check dalam 5 menit |

## Dampak (waktu terbuang, jumlah kegagalan)
| Metrik | Sebelum otomasi | Sesudah otomasi |
|---|---|---|
| Lead Time | 16 menit | 5 menit |
| Jumlah langkah manual | 10 | 3 |
| Jumlah kegagalan | 1 kegagalan tercatat (Tabel 4.4 laporan) | 0 |
| Kebutuhan komunikasi Dev - Ops | 5 pertanyaan yang seharusnya diajukan | 0 |

- Pertanyaan yang seharusnya diajukan kepada Development: apa saja dependensi yang dibutuhkan, versi Python yang dibutuhkan, perlu tidaknya virtual environment, struktur folder proyek, serta port dan endpoint yang dipakai.
- Value Stream Map: total Process Time 47 menit dan total Wait Time 13 menit, dengan Flow Efficiency 78,33%.
- Aktivitas dengan %C/A terendah: serah-terima artefak (0%) dan penulisan dokumen serah-terima (37,5%).

## Akar Masalah pada SISTEM (bukan pada orang)
- Tidak ada format serah-terima baku yang mewajibkan daftar dependensi, versi, dan langkah persiapan lingkungan.
- Berkas dependensi terkunci tidak menjadi bagian wajib dari artefak, sehingga dapat tertinggal tanpa disadari.
- Lingkungan Development dan Operations tidak distandarkan (keberadaan virtual environment, paket sistem, dan versi Python berbeda).
- Tidak ada verifikasi otomatis bahwa artefak dapat berjalan di lingkungan bersih sebelum diserahkan.
- Komunikasi hanya satu arah melalui dokumen, sehingga informasi yang absen tidak dapat dikoreksi pada saat itu juga.

## Tindakan Perbaikan (action items) + penanggung jawab peran
| No | Tindakan | Penanggung jawab | Status |
|---|---|---|---|
| 1 | Menyertakan `requirements.txt` dengan versi terkunci pada setiap artefak | Development | Selesai |
| 2 | Membuat `setup.sh` yang menyiapkan virtual environment, memasang dependensi, dan menjalankan health check | Development | Selesai |
| 3 | Menyerahkan artefak melalui repository dengan `.gitignore` dibuat sebelum commit pertama | Development | Selesai |
| 4 | Menetapkan aturan bahwa artefak baru diserahkan setelah `./setup.sh` lulus di lingkungan bersih | Development dan Operations | Direncanakan |

## Pelajaran yang Diambil
- Kegagalan bersumber dari desain proses serah-terima, bukan dari kelalaian individu.
- Prosedur yang dapat dijalankan dan diuji secara otomatis lebih andal daripada dokumen instruksi manual.
- Otomasi menurunkan Lead Time dari 16 menit menjadi 5 menit, langkah manual dari 10 menjadi 3, serta menghapus kegagalan dan kebutuhan komunikasi antara Development dan Operations.
- Value Stream Map membantu menunjuk bottleneck berdasarkan data, bukan dugaan.
