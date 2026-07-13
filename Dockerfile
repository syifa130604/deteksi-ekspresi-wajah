# Gunakan image Python resmi yang stabil
FROM python:3.10-slim

# Atur direktori kerja di dalam kontainer
WORKDIR /app

# Salin file requirements terlebih dahulu agar efisien saat build
COPY requirements.txt .

# Instal semua library yang dibutuhkan
RUN pip install --no-cache-dir -r requirements.txt

# Salin seluruh file proyek dari laptop ke dalam kontainer
COPY . .

# Berikan hak akses penuh ke folder agar Hugging Face bisa menulis file cache/gambar jika diperlukan
RUN chmod -R 777 /app

# Jalankan aplikasi Flask pada port 7860 (Port wajib untuk Hugging Face)
CMD ["python", "app.py"]