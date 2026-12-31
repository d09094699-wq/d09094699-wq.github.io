import subprocess
import urllib.request
import urllib.parse
from google import genai
from datetime import datetime

# --- CONFIGURACIÓN LISTA ---
TELEGRAM_TOKEN = "9027052720:AAGMc061wj_rQXklNiq3EUlLnEWrfdXjjaA"
TELEGRAM_CANAL = "@noticias_ai"

u_web = "https://" + "d09094699-wq.github.io/"
u_tag = "https://" + "https://quge5.com"
u_tg = "https://" + "api.telegram.org/bot" + TELEGRAM_TOKEN + "/sendMessage"

# 1. Redactar artículo con Gemini
client = genai.Client()
prompt = (
    "Escribe un artículo corto, muy llamativo y útil sobre una novedad actual "
    "en inteligencia artificial, trucos de celular, apps útiles o finanzas digitales. "
    "Usa formato HTML limpio (solo etiquetas <h2>, <p> y <ul>/<li>). "
    "Empieza con un titular <h2> que despierte mucha curiosidad."
)

print("1. Redactando artículo con Gemini...")
response = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
contenido_ia = response.text
fecha_hoy = datetime.now().strftime("%d/%m/%Y %H:%M")

# Extraer titular limpio para Telegram
titular = "Nueva tendencia tech"
for linea in contenido_ia.splitlines():
    if "<h2>" in linea:
        titular = linea.replace("<h2>", "").replace("</h2>", "").strip()
        break

# 2. Guardar HTML con verificación y anuncio de Monetag
plantilla_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="monetag" content="80062c5cebdbaf0540abce05222c827b">
    <title>{titular}</title>
    <style>
        body {{ font-family: sans-serif; max-width: 700px; margin: auto; padding: 20px; line-height: 1.6; background: #f4f4f9; color: #333; }}
        .card {{ background: white; padding: 25px; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }}
        .fecha {{ color: #777; font-size: 0.9em; }}
    </style>
    <script src="{u_tag}" data-zone="329848" async data-cfasync="false"></script>
</head>
<body>
    <div class="card">
        <p class="fecha">Publicado: {fecha_hoy}</p>
        {contenido_ia}
    </div>
</body>
</html>"""

with open("index.html", "w", encoding="utf-8") as archivo:
    archivo.write(plantilla_html)

# 3. Publicar en GitHub Pages
print("2. Subiendo a la web...")
subprocess.run(["git", "add", "."], check=True)
subprocess.run(["git", "commit", "-m", f"Post {fecha_hoy}"], check=True)
subprocess.run(["git", "push"], check=True)

# 4. Publicar automáticamente en tu canal de Telegram
print("3. Enviando a Telegram...")
mensaje = f"🔥 {titular}\n\n👉 Léelo completo aquí:\n{u_web}"
datos = urllib.parse.urlencode({"chat_id": TELEGRAM_CANAL, "text": mensaje}).encode()
urllib.request.urlopen(u_tg, data=datos)

print("¡ÉXITO TOTAL! Web actualizada y publicada en @noticias_ai.")
