import subprocess
from google import genai
from datetime import datetime

# 1. Conecta con Gemini
client = genai.Client()

prompt = (
    "Escribe un artículo corto, muy llamativo y útil sobre una novedad actual "
    "en inteligencia artificial, trucos de celular, apps útiles o finanzas digitales. "
    "Usa formato HTML limpio (solo etiquetas <h2>, <p> y <ul>/<li>). "
    "Empieza con un titular <h2> que despierte mucha curiosidad."
)

print("1. Redactando artículo con Gemini...")
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

contenido_ia = response.text
fecha_hoy = datetime.now().strftime("%d/%m/%Y %H:%M")

# 2. Plantilla web con tu verificación y tu anuncio de Monetag
plantilla_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="monetag" content="80062c5cebdbaf0540abce05222c827b">
    <title>Tendencias Tech & IA</title>
    <style>
        body {{ font-family: sans-serif; max-width: 700px; margin: auto; padding: 20px; line-height: 1.6; background: #f4f4f9; color: #333; }}
        .card {{ background: white; padding: 25px; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }}
        .fecha {{ color: #777; font-size: 0.9em; }}
    </style>
    <script src="https://quge5.com/88/tag.min.js" data-zone="329848" async data-cfasync="false"></script>
</head>
<body>
    <div class="card">
        <p class="fecha">Publicado: {fecha_hoy}</p>
        {contenido_ia}
    </div>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as archivo:
    archivo.write(plantilla_html)

# 3. Subir automáticamente a internet
print("2. Publicando en la web...")
subprocess.run(["git", "add", "."], check=True)
subprocess.run(["git", "commit", "-m", f"Post {fecha_hoy}"], check=True)
subprocess.run(["git", "push"], check=True)

print("¡LISTO! Ya está publicado con anuncios en: https://github.io")
