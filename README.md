# 🐍 Black Mamba - aespa Lyrics Animation

Proyek sederhana ini menampilkan lirik lagu **"Black Mamba" dari aespa** (bagian pre-chorus & chorus) di terminal dengan efek animasi mengetik (typewriter effect). Dibangun menggunakan Python standar, program ini mencetak karakter secara berurutan dengan jeda waktu yang telah ditentukan untuk menyesuaikan dengan ritme aslinya.

## ✨ Fitur

- **Efek Mengetik Otomatis**: Lirik muncul huruf demi huruf seolah-olah diketik secara langsung.
- **Warna Terminal Kustom**: Teks ditampilkan dengan warna teks ungu muda (menggunakan ANSI Escape Codes) agar sesuai dengan estetika lagu.
- **Timing Fleksibel**: Masing-masing baris lirik memiliki pengaturan kecepatan ketik (`kecepatan`) dan durasi tunggu jeda antar baris (`jeda`) secara individual.
- **Penanganan Interupsi**: Jika program dihentikan paksa (Ctrl+C), warna terminal akan diatur ulang menjadi default secara otomatis.

## 🚀 Cara Menjalankan

Program ini tidak memerlukan pustaka eksternal. Anda hanya membutuhkan **Python 3** untuk menjalankannya.

1. Buka Terminal / Command Prompt.
2. Arahkan direktori (menggunakan perintah `cd`) ke tempat file `lyrics.py` berada.
3. Jalankan script menggunakan perintah berikut:

```bash
python lyrics.py
```

## ⚙️ Cara Kerja Program (Diagram Alur)

Berikut adalah _Mermaid Diagram_ yang menjelaskan alur kerja dan logika di balik skrip `lyrics.py`:

```mermaid
graph TD
    A([Mulai Program]) --> B[Impor modul sys & time];
    B --> C[Definisikan fungsi cetak_lirik];
    C --> D[Kumpulan list data Lirik dengan: <br> Teks, Kecepatan Per Karakter, Jeda];
    D --> E[Cetak Judul Lagu & Warna ANSI];
    E --> F{Ambil Baris Lirik Berikutnya};

    F -- Ada Baris Lirik --> G{Ambil Karakter Berikutnya};
    G -- Ada Karakter --> H[Cetak Karakter sys.stdout.write];
    H --> I[Bilas/Flush agar teks langsung tampil];
    I --> J[Tunda / time.sleep Kecepatan];
    J --> G;

    G -- Karakter Habis --> K[Cetak Baris Baru / Print];
    K --> L[Tunda / time.sleep Jeda];
    L --> F;

    F -- Lirik Habis --> M[Cetak Penutup Tycami Tech & Reset Warna];
    M --> N([Selesai]);

    %% Error Handling Loop
    subgraph Exception Handling
    O[Try: cetak_lirik]
    P[Except: KeyboardInterrupt]
    Q[Cetak 'Paused.' & Reset Warna]
    O -. Jika User tekan Ctrl+C .-> P
    P --> Q
    end

    style A fill:#4CAF50,stroke:#333,stroke-width:2px,color:#fff
    style N fill:#F44336,stroke:#333,stroke-width:2px,color:#fff
```

## 📂 Contoh Struktur Data

Program ini menggunakan List of Tuples yang berisikan string lirik Bahasa Korea (Hangul) serta konfigurasi waktunya. Format yang digunakan adalah:

```python
lirik = [
    # (Teks Lirik, Waktu per Karakter, Waktu Jeda Akhir Baris)
    ("거울 속의 나는 네가 아닐까", 0.25, 1.2),
    # ... dst ...
]
```
