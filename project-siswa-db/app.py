from flask import Flask, render_template, request, redirect
import mysql.connector
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io
import base64
import os

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(
        host=os.environ.get("MYSQLHOST"),
        user=os.environ.get("MYSQLUSER"),
        password=os.environ.get("MYSQLPASSWORD"),
        database=os.environ.get("MYSQLDATABASE"),
        port=int(os.environ.get("MYSQLPORT", 3306))
    )

@app.route("/")
def home():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM siswa")
    siswa = cursor.fetchall()
    conn.close()
    return render_template("index.html", siswa=siswa)

@app.route("/tambah", methods=["POST"])
def tambah():
    nama = request.form["nama"]
    nilai = int(request.form["nilai"])
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO siswa (nama, nilai) VALUES (%s, %s)", (nama, nilai))
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/grafik")
def grafik():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT nama, nilai FROM siswa")
    data = cursor.fetchall()
    conn.close()
    if len(data) == 0:
        return "Belum ada data siswa!"
    nama = [row[0] for row in data]
    nilai = [row[1] for row in data]
    plt.figure()
    plt.bar(nama, nilai, color="pink")
    plt.title("Grafik Nilai Siswa")
    plt.xlabel("Nama")
    plt.ylabel("Nilai")
    plt.ylim(0, 100)
    img = io.BytesIO()
    plt.savefig(img, format='png')
    img.seek(0)
    grafik_url = base64.b64encode(img.getvalue()).decode()
    plt.close()
    return f'<img src="data:image/png;base64,{grafik_url}">'

@app.route("/hapus/<int:id>")
def hapus(id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM siswa WHERE id = %s", (id,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
