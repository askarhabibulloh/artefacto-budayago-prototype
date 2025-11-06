# Artefacto Budayago

## Tentang Project

Artefacto Budayago adalah prototipe aplikasi web yang menggunakan model machine learning untuk mengidentifikasi artefak sejarah. Prototipe ini berfokus pada artefak dari sejarah Indonesia, dengan potensi untuk diperluas ke situs-situs sejarah lain di masa depan.

model dalam prototipe ini bisa diakses di web https://artefacto.my.id/

## Memulai

### Prasyarat

- Python 3.x
- Flask
- Jupyter Notebook

### Menjalankan Aplikasi Web

1.  Arahkan ke direktori `web-app`:
    ```bash
    cd web-app
    ```
2.  Instal dependensi yang diperlukan:
    ```bash
    pip install -r requirements.txt
    ```
3.  Jalankan aplikasi:
    ```bash
    python run.py
    ```
4.  Buka browser web Anda dan buka `http://127.0.0.1:5000/`.

## Model Machine Learning

Model machine learning terletak di direktori `machine-learning-nodel`. Notebook `budaya.ipynb` berisi kode untuk melatih dan mengevaluasi model.

## Pengembangan Masa Depan

Proyek ini saat ini merupakan prototipe. Pengembangan di masa depan dapat mencakup:

- Memperluas dataset untuk memasukkan artefak dari situs sejarah lain.
- Meningkatkan akurasi model machine learning.
- Menambahkan lebih banyak fitur ke aplikasi web, seperti akun pengguna dan kemampuan untuk menyimpan hasil.
