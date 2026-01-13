from flask import Flask, render_template, request, redirect, url_for
import json
from datetime import datetime

app = Flask(__name__)

KEY_FILE = "keys.json"

def key_gecerli_mi(key: str) -> tuple[bool, str]:
    try:
        with open(KEY_FILE, "r", encoding="utf-8") as f:
            keys = json.load(f)
    except Exception:
        return False, "Key dosyası okunamadı."

    if key not in keys:
        return False, "Key geçersiz."

    try:
        bitis = datetime.strptime(keys[key], "%Y-%m-%d")
    except Exception:
        return False, "Key tarih formatı hatalı."

    if datetime.now() > bitis:
        return False, "Key süresi dolmuş."

    kalan_gun = (bitis - datetime.now()).days
    return True, f"Giriş başarılı. Kalan gün: {kalan_gun}"

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        key = request.form.get("key", "").strip()
        ok, msg = key_gecerli_mi(key)
        if ok:
            return redirect(url_for("ara"))
        return render_template("login.html", hata=msg)

    return render_template("login.html", hata=None)

@app.route("/ara", methods=["GET", "POST"])
def ara():
    if request.method == "POST":
        data = {
            "marka": request.form.get("marka", ""),
            "model": request.form.get("model", ""),
            "km_min": request.form.get("km_min", ""),
            "km_max": request.form.get("km_max", ""),
            "il": request.form.get("il", ""),
            "ilce": request.form.get("ilce", ""),
            "boyali": request.form.get("boyali", "farketmez"),
            "agir_hasar": request.form.get("agir_hasar", "farketmez"),
        }
        # Şimdilik sadece ekrana basıyoruz (sonra site aramasına bağlarız)
        return render_template("search.html", sonuc=data, basarili=True)

    return render_template("search.html", sonuc=None, basarili=False)

if __name__ == "__main__":
    app.run(debug=True)
