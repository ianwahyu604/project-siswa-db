from flask import Flask, render_template, request, redirect
import matplotlib
matplotlib.use('Agg')  # penting! supaya bisa jalan di Flask
import matplotlib.pyplot as plt
import io
import base64

app = Flask(__name__)

siswa = []

@app.route("/")
def home():
    return render_template("index.html", siswa=siswa)

@app.route("/tambah", methods=["POST"])
def tambah():
    nama = request.form["nama"]
    nilai = int(request.form["nilai"])
    siswa.append({"nama": nama, "nilai": nilai})
    return redirect("/")

@app.route("/grafik")
def grafik():
    if len(siswa) == 0:
        return "Belum ada data siswa!"
    
    nama = [s["nama"] for s in siswa]
    nilai = [s["nilai"] for s in siswa]
    
    plt.figure()
    plt.bar(nama, nilai, color="pink")
    plt.title("Grafik Nilai Siswa")
    plt.xlabel("Nama")
    plt.ylabel("Nilai")
    plt.ylim(0, 100)
    
    # Simpan grafik ke memory
    img = io.BytesIO()
    plt.savefig(img, format='png')
    img.seek(0)
    grafik_url = base64.b64encode(img.getvalue()).decode()
    plt.close()
    
    return f'<img src="data:image/png;base64,{grafik_url}">'    


if __name__ == "__main__":
    app.run(debug=True)
    