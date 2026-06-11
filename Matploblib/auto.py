import os
import shutil

# Buat folder berdasarkan jenis file
kategori = {
    "Gambar": [".jpg", ".jpeg", ".png", ".gif"],
    "Dokumen": [".pdf", ".docx", ".txt"],
    "Video": [".mp4", ".avi", ".mkv"],
    "Kode": [".py", ".js", ".html", ".css"]
}

# Buat foldernya
for folder in kategori:
    os.makedirs(folder, exist_ok=True)

# Pindahkan file ke folder yang sesuai
for file in os.listdir("."):
    if os.path.isfile(file):
        ekstensi = os.path.splitext(file)[1].lower()
        for folder, ekstensi_list in kategori.items():
            if ekstensi in ekstensi_list:
                shutil.move(file, folder)
                print(f"{file} → {folder}/")
                break

print("Folder berhasil dirapikan!")