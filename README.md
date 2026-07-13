---
title: Deteksi Ekspresi Wajah
emoji: 🏢
colorFrom: blue
colorTo: indigo
sdk: gradio
sdk_version: 4.44.0
app_file: app.py
pinned: false
---

# Sistem Deteksi Ekspresi Wajah Real-Time Berbasis Deep Learning

Proyek ini merupakan implementasi sistem deteksi dan klasifikasi ekspresi wajah (emosi) secara *real-time* berbasis web. Sistem dikembangkan menggunakan metode **Transfer Learning** dengan arsitektur utama **Xception** untuk mengklasifikasikan citra wajah ke dalam 5 kategori ekspresi: *Jijik, Marah, Sedih, Senang,* dan *Takut*. Proyek ini disusun untuk memenuhi komponen penilaian Capstone Project pada mata kuliah Kecerdasan Buatan.

## 👤 Identitas Pengembang
- **Nama**          : Syifa Kanita Putri
- **NIM**           : 301240016
- **Program Studi** : Teknik Informatika
- **Project**      : TCAPSTONE PROJECT KECERDASAN BUATAN

---

## 🖥️ Tampilan Antarmuka Aplikasi Web
Berikut adalah dokumentasi antarmuka dari Sistem Deteksi Ekspresi Wajah saat berhasil melakukan komputasi prediksi:

![Tampilan Web Deteksi Ekspresi Wajah](static/tampilan_web.jpg)  
*Catatan: Anda dapat mengganti tautan gambar di atas dengan file screenshot web Anda sendiri (misal disimpan di folder static) setelah melakukan push.*

### 📝 Penjelasan Singkat Alur Kerja Sistem:
1. **Input Citra**: Pengguna mengunggah gambar wajah melalui area *drag-and-drop* yang interaktif pada panel kiri web.
2. **Komputasi Backend**: Gambar dikirim ke backend Flask tanpa melalui *virtual environment* tambahan, lalu di-rescale dan disesuaikan ke resolusi target 299 × 299 piksel sesuai standar input jaringan saraf.
3. **Inferensi Model Xception**: Jaringan saraf tiruan berbasis transfer learning melakukan inferensi untuk menghasilkan kategori emosi dengan nilai keyakinan (*confidence score*) tertinggi.
4. **Visualisasi Komparatif**: Di samping menampilkan hasil prediksi, sistem secara transparan menampilkan grafik hasil eksperimen proses *training* (Akurasi dan Loss) guna memberikan bukti ilmiah performa model Xception dibandingkan dengan MobileNetV2.

---

## 🚀 Fitur Utama
- **Klasifikasi Ekspresi Wajah**: Memproses unggahan gambar wajah (format JPG/PNG) dan memprediksi kategori emosi secara instan.
- **Tingkat Keyakinan (Confidence Score)**: Menampilkan persentase keyakinan model terhadap hasil prediksi ekspresi wajah.
- **Visualisasi Eksperimen Ilmiah**: Halaman web dilengkapi dengan grafik komparatif hasil *training* (Akurasi Validasi dan Loss Validasi) yang membandingkan performa model utama (**Xception**) dengan model pembanding (**MobileNetV2**).
- **Modern & Responsive UI**: Antarmuka berbasis web yang dirancang menggunakan Bootstrap dengan animasi interaktif untuk pengalaman pengguna yang optimal.

## 📊 Hasil Eksperimen Model
Berdasarkan eksperimen yang telah dilakukan pada proses *training* dan validasi, performa kedua arsitektur model adalah sebagai berikut:
1. **Xception (Model Utama)**: Menunjukkan tren peningkatan akurasi validasi yang konsisten serta penurunan nilai *loss* yang lebih stabil sepanjang epoch pengerjaan.
2. **MobileNetV2 (Model Pembanding)**: Digunakan sebagai *baseline* perbandingan untuk menganalisis efisiensi komputasi dan akurasi model transfer learning.

## 🛠️ Teknologi yang Digunakan
- **Bahasa Pemrograman**: Python
- **Framework Web**: Flask
- **Deep Learning & Komputasi**: TensorFlow, Keras, NumPy
- **Visualisasi Data**: Matplotlib, Jupyter Notebook
- **Desain Antarmuka**: HTML5, CSS3, Bootstrap

## 📂 Struktur Direktori Proyek
```text
Proyek-Xception-Wajah/
│
├── static/
│   └── grafik_perbandingan.png  # Grafik visualisasi akurasi & loss model
├── templates/
│   └── index.html               # Halaman antarmuka utama aplikasi web
├── app.py                       # Backend Flask untuk routing dan inferensi model
├── training_xception.ipynb      # Jupyter Notebook proses eksperimen & training model
├── requirements.txt             # Daftar dependensi/library Python yang digunakan
└── README.md                    # Dokumentasi proyek