import sys
import time

def cetak_lirik():
    # Mendefinisikan kode ANSI untuk warna Ungu dan Reset
    UNGU = '\033[95m'
    RESET = '\033[0m'

    # Struktur: (Teks Lirik, Kecepatan Ketik, Jeda Baris)
    lirik = [
        ("거울 속의 나는 네가 아닐까", 0.25, 1.2),
        ("일그러져버린 환영인 걸까", 0.28, 1.5),
        ("다시 너와 연결될 수 있다면", 0.27, 1.2),
        ("너를 만나고 싶어 이제", 0.27, 1.8),
        ("모든 걸 삼켜버릴", 0.15, 0.1),
        ("Black Mamba", 0.08, 2.0)
    ]

    # Menyalakan warna ungu mulai dari judul lagu
    print(f"\n{UNGU}--- aespa - Black Mamba ---\n")
    time.sleep(0.5)

    for baris, kecepatan, jeda in lirik:
        for karakter in baris:
            sys.stdout.write(karakter)
            sys.stdout.flush()
            time.sleep(kecepatan)
        
        print() 
        time.sleep(jeda)

    print(f"\n--- Tycami Tech ---{RESET}")

if __name__ == "__main__":
    try:
        cetak_lirik()
    except KeyboardInterrupt:
        print("\033[0m\n\nPaused.")