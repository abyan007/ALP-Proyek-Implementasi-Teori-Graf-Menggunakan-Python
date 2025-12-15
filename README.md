# Implementasi Teori Graf Menggunakan Python

Project ini dibuat untuk mempelajari teori graf menggunakan Python
dengan library NetworkX dan Matplotlib.

# Fitur
- Menambah node & edge
- Visualisasi graf
- Jalur terpendek
- BFS, DFS
- Dijkstra
- Deteksi cycle
- Konektivitas graf

# Cara Menjalankan
bash
pip install -r requirements.txt
python main.py
python afl3.py

# Implementasi Teori Graf Menggunakan Python

# Deskripsi Project

Program ini memanfaatkan library **NetworkX** dan **Matplotlib** untuk membangun, menganalisis, dan memvisualisasikan graf.

Pada project ini dibuat sebuah **class `Graf`** yang menyediakan berbagai metode dasar dan lanjutan dalam teori graf, seperti:

Menambah simpul (node)
Menambah sisi (edge) berbobot
Visualisasi graf
Menentukan jalur terpendek
Analisis konektivitas
Deteksi cycle
BFS, DFS, dan Algoritma Dijkstra

Selain itu, project ini juga menyelesaikan seluruh soal AFL-3 menggunakan class `Graf` yang telah dibuat.

---

# Teknologi yang Digunakan

* Python 3
* NetworkX
* Matplotlib

---

# Struktur Project

```
graf-project/
graf.py   # Class Graf (inti program)
main.py          # Contoh penggunaan dasar class Graf
afl3.py          # Penyelesaian soal AFL-3
requirements.txt# Daftar library Python
README.md        # Dokumentasi project
```

---

# Cara Menjalankan Program

# 1️. Pastikan Python sudah terinstall

Cek versi Python:

bash
python --version

# 2️. Install library yang dibutuhkan

bash
pip install -r requirements.txt

Atau manual:

bash
pip install networkx matplotlib

# 3️. Menjalankan contoh dasar

bash
python main.py

Program akan menampilkan:

Visualisasi graf
Jalur terpendek
Visualisasi jalur terpendek

# 4️. Menjalankan penyelesaian AFL-3

bash
python afl3.py

Program akan menampilkan:

Visualisasi graf untuk setiap soal
Derajat simpul
BFS dan DFS
Deteksi cycle
Konektivitas graf
Jalur terpendek menggunakan Dijkstra

---

# Penjelasan Singkat AFL-3

Soal 1: Analisis graf tak berarah (derajat, cycle, konektivitas)
Soal 2: Graf terarah berbobot (path, cycle, strongly connected, shortest path)
Soal 3: BFS, DFS, dan Algoritma Dijkstra

Seluruh soal diselesaikan menggunakan metode-metode yang terdapat dalam class `Graf`.

---

Kesimpulan

Project ini berhasil mengimplementasikan teori graf menggunakan Python dan NetworkX. Seluruh metode dasar dan lanjutan berjalan dengan baik serta mampu menyelesaikan soal-soal AFL-3 sesuai dengan konsep teori graf.

---


Nama: Muh. Abyan Athaillah Adnan


