import pandas as pd
import matplotlib.pyplot as plt
import random

x = random.randint(1000, 10000)
y = random.randint(1000, 10000)
z = random.randint(1000, 10000)

# Buat data
data = {
    "kategori": ["Makan", "Transport", "Hobi"],
    "jumlah": [x, y, z]
}

# Buat DataFrame (tabel data)
df = pd.DataFrame(data)

# Lihat info data
print(df.head())  # tampilkan 5 baris pertama
print(df.describe())  # statistik data


# Rata-rata jumlah
print(f"Rata-rata jumlah: {df['jumlah'].mean()}")

# Urutkan berdasarkan jumlah
df_sorted = df.sort_values("jumlah", ascending=False)
print(df_sorted)

# Warna berbeda tiap batang
warna = ["steelblue", "tomato", "green"]

plt.bar(df["kategori"], df["jumlah"], color=warna)
plt.title("Pengeluaran Bulanan")
plt.xlabel("kategori")
plt.ylabel("Jumlah")
plt.ylim(1000, 10000)

# Tambah angka di atas batang
for i, jumlah in enumerate(df["jumlah"]):
    plt.text(i, jumlah + 1, str(jumlah), ha="center")

plt.show()