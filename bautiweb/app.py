from flask import Flask, render_template, request
from urllib.parse import quote

app = Flask(__name__)

TU_NUMERO = "5492241564499"  # reemplazá por tu número real

@app.route("/", methods=["GET", "POST"])
def inicio():
    mensaje = ""
    whatsapp_link = ""

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        negocio = request.form.get("negocio", "").strip()

        if nombre and negocio:
            texto = (
    f"Hola Bautista! 👋\n\n"
    f"Soy {nombre} y tengo un emprendimiento de {negocio}.\n\n"
    f"Me interesa tener una página web para mi negocio y quería que me cuentes:\n"
    f"- Qué opciones tenés\n"
    f"- Precios 💰\n"
    f"- Tiempos de entrega ⏱️\n\n"
    f"Quedo atento, gracias! 🙌"
)
        whatsapp_link = f"https://wa.me/{TU_NUMERO}?text={quote(texto)}"
        mensaje = "Listo. Tocá el botón y enviame el mensaje por WhatsApp."
    else:
        mensaje = "Completá tu nombre y tu emprendimiento."

    return render_template(
        "index.html",
        mensaje=mensaje,
        whatsapp_link=whatsapp_link
    )

if __name__ == "__main__":
    app.run(debug=True)