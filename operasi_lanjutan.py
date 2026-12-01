"""Operasi matematika lanjutan untuk kalkulator DDP1."""


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        return "Error: Tidak bisa membagi dengan nol!"
    return a / b


if __name__ == "__main__":
    print(f"10 * 4 = {kali(10, 4)}")
    print(f"10 / 4 = {bagi(10, 4)}")
