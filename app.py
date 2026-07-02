from flask import Flask, render_template, request, redirect, url_for, session, flash
from functools import wraps

app = Flask(__name__)
app.secret_key = "supersecretkey"  # ganti dengan random string

# ================================
# RULES: Minat -> Jurusan + Alasan
# ================================
jurusan_rules = {
    "Informatika": (["Logika", "Matematika", "Komputer", "Coding"],
                    "Kamu suka logika, matematika, dan teknologi komputer → cocok di Informatika."),
    "Teknik Komputer": (["Elektronika", "Hardware", "Komputer", "Logika"],
                        "Kamu suka komputer dari sisi perangkat keras & sistem → cocok di Teknik Komputer."),
    "Teknik Elektro": (["Elektronika", "Fisika", "Energi", "Listrik"],
                       "Kamu tertarik dengan listrik & sistem kelistrikan → cocok di Teknik Elektro."),
    "Teknik Sipil": (["Matematika", "Fisika", "Bangunan", "Desain Struktur"],
                     "Kamu suka merancang & membangun infrastruktur → cocok di Teknik Sipil."),
    "Teknik Mesin": (["Fisika", "Mekanik", "Otomotif", "Desain"],
                     "Kamu suka mesin, mekanika, & teknologi → cocok di Teknik Mesin."),
    "Teknik Lingkungan": (["Biologi", "Kimia", "Alam", "Sustainability"],
                          "Kamu peduli lingkungan & teknologi ramah lingkungan → cocok di Teknik Lingkungan."),
    "Teknik Kimia": (["Kimia", "Eksperimen", "Pabrik", "Industri"],
                     "Kamu suka kimia & proses industri → cocok di Teknik Kimia."),
    "Arsitektur": (["Seni", "Desain", "Matematika", "Bangunan"],
                   "Kamu suka seni, desain, & bangunan → cocok di Arsitektur."),
    "DKV": (["Seni", "Kreativitas", "Komunikasi Visual", "Media"],
            "Kamu suka seni & desain kreatif → cocok di DKV."),
    "Hukum": (["Membaca", "Analisis", "Debat", "Keadilan"],
              "Kamu suka logika, debat, & keadilan → cocok di Hukum."),
    "Kedokteran": (["Biologi", "Kesehatan", "Menolong Orang"],
                   "Kamu suka biologi & membantu orang lain → cocok di Kedokteran."),
    "Ilmu Komunikasi": (["Komunikasi", "Menulis", "Public Speaking", "Media"],
                        "Kamu suka berbicara, menulis, & media → cocok di Ilmu Komunikasi."),
    "Ekonomi": (["Matematika", "Bisnis", "Analisis Data", "Manajemen"],
                "Kamu tertarik bisnis, manajemen, & ekonomi → cocok di Ekonomi."),
    "Teknik Pertambangan": (["Geologi", "Fisika", "Lapangan", "Eksplorasi"],
                            "Kamu tertarik eksplorasi sumber daya alam → cocok di Teknik Pertambangan."),
    "Teknik Kelautan": (["Kelautan", "Fisika", "Matematika", "Alam"],
                        "Kamu suka laut, teknologi, & eksplorasi → cocok di Teknik Kelautan."),
    "Pertanian": (["Biologi", "Alam", "Lingkungan", "Teknologi Pangan"],
                  "Kamu tertarik dengan tanaman & pangan → cocok di Pertanian."),
    "Psikologi": (["Manusia", "Emosi", "Membantu Orang", "Analisis"],
                  "Kamu suka memahami perilaku & pikiran manusia → cocok di Psikologi."),
    "Matematika": (["Logika", "Analisis", "Angka", "Problem Solving"],
                   "Kamu suka berhitung, analisis, & logika → cocok di Matematika."),
}

# ======================
# Decorator untuk login
# ======================
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "nama" not in session:
            flash("Silakan login terlebih dahulu.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function

# ======================
# ROUTES
# ======================

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        nama = request.form.get("nama")
        if nama:
            session["nama"] = nama
            return redirect(url_for("form"))
        flash("Nama harus diisi!", "danger")
    # Jika sudah login, tidak boleh kembali ke login
    if "nama" in session:
        return redirect(url_for("form"))
    return render_template("login.html")

@app.route("/form", methods=["GET", "POST"])
@login_required
def form():
    minat_list = sorted({m for v in jurusan_rules.values() for m in v[0]})  # kumpulin semua minat unik

    if request.method == "POST":
        selected_minat = request.form.getlist("minat")

        if not selected_minat:
            flash("Pilih minimal satu minat dulu ya!", "danger")
            return redirect(url_for("form"))

        jurusan_terpilih = None
        alasan = "Kami tidak menemukan jurusan yang sesuai dengan minatmu."

        for jurusan, (minat, alasan_jurusan) in jurusan_rules.items():
            if any(m in selected_minat for m in minat):
                jurusan_terpilih = jurusan
                alasan = alasan_jurusan
                break

        return render_template("result.html", nama=session["nama"],
                               jurusan=jurusan_terpilih, alasan=alasan)

    return render_template("form.html", nama=session["nama"], minat_list=minat_list)

@app.route("/logout")
@login_required
def logout():
    session.pop("nama", None)
    flash("Kamu sudah logout.", "info")
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
