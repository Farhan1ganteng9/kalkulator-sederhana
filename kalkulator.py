"""Kalkulator CLI sederhana: tambah, kurang, kali, dan bagi."""


def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        raise ValueError("Tidak bisa membagi dengan nol.")
    return a / b


OPERASI = {"1": ("tambah", tambah), "2": ("kurang", kurang),
           "3": ("kali", kali), "4": ("bagi", bagi)}


def main():
    print("=== Kalkulator Sederhana ===")
    while True:
        print("\n1. Tambah  2. Kurang  3. Kali  4. Bagi  5. Keluar")
        pilihan = input("Pilih operasi (1-5): ").strip()
        if pilihan == "5":
            print("Sampai jumpa!")
            break
        if pilihan not in OPERASI:
            print("Pilihan tidak dikenal, coba lagi.")
            continue
        try:
            a = float(input("Angka pertama: "))
            b = float(input("Angka kedua: "))
            nama, fungsi = OPERASI[pilihan]
            print(f"Hasil {nama}: {fungsi(a, b)}")
        except ValueError as galat:
            print(f"Kesalahan: {galat}")


if __name__ == "__main__":
    main()
