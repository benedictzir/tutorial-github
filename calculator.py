"""Kalkulator Sederhana untuk Tutorial Git & GitHub DDP1."""


def sapa_pengguna():
    print("=== Kalkulator DDP1 v2 (Fitur Baru) ===")
    print("Halo! Ini versi dari branch fitur-konflik.")


def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def main():
    sapa_pengguna()
    angka1 = 10
    angka2 = 4

    print(f"{angka1} + {angka2} = {tambah(angka1, angka2)}")
    print(f"{angka1} - {angka2} = {kurang(angka1, angka2)}")


if __name__ == "__main__":
    main()
