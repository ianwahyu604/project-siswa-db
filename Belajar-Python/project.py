import random


class TebakAngka:
    def __init__(self):
        self.angka = random.randint(1, 10)
        self.nyawa = 3
        self.percobaan = 0

    def tebak(self, angka):
        self.percobaan += 1
        if angka == self.angka:
            print(f"🎉 Benar! Kamu menebak dalam {self.percobaan} percobaan!")
            return True
        elif angka > self.angka:
            print("📉 Terlalu besar!")
        else:
            print("📈 Terlalu kecil!")
        self.nyawa -= 1
        print(f"❤️ Sisa nyawa: {self.nyawa}")
        return False

    def main(self):
        print("🎮 Selamat datang di Tebak Angka!")
        print("Tebak angka antara 1-10\n")

        while self.nyawa > 0:
            tebakan = int(input("Tebakan kamu: "))
            if self.tebak(tebakan):
                skor = self.nyawa * 100 - self.percobaan * 10
                print(f"⭐ Skor kamu: {skor}")
                break
        else:
            print(f"💀 Game over! Angkanya adalah {self.angka}")

game = TebakAngka()
game.main()