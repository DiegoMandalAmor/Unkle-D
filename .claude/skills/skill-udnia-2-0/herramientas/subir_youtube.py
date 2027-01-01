"""Sube shorts a YouTube SIEMPRE en privado, y los publica o programa SOLO con el "si" del usuario.

La llave (client_secret.json) y el permiso (token.json) viven FUERA de OneDrive, en
%USERPROFILE%\\shorts-subidas\\ (cada socio tiene los suyos). Nunca se comparten ni se suben al chat.

Uso (PY = Python del kit):
  PY subir_youtube.py login
      Abre el navegador: elige el canal y acepta. (App en modo "Prueba": el permiso dura 7 dias;
      cuando venza, el script lo avisa y basta con repetir "login".)
  PY subir_youtube.py subir <video.mp4> <SCRIPT.md o titulo.txt> [--programar 2026-11-21T18:00] [--miniatura img.png]
      Sube en PRIVADO con titulo y descripcion. Con --programar queda privado y YouTube lo publica
      solo a esa hora (hora del Este de EE. UU.; otra zona: YT_ZONA=America/Chicago). Usa --programar unicamente con el "si" explicito del usuario.
  PY subir_youtube.py publicar <video_id>      -> lo pone publico YA (solo con el "si" del usuario)
  PY subir_youtube.py estado <video_id>        -> muestra privacidad y fecha programada
  PY subir_youtube.py miniatura <video_id> <img> -> cambia la miniatura de un video ya subido
"""
import datetime as dt
import os
import re
import sys
from zoneinfo import ZoneInfo

sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # los emojis del titulo rompian la consola de Windows

try:  # usar los certificados de Windows (el antivirus puede interceptar HTTPS y Python no lo reconoce)
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass

from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

CARPETA = os.path.join(os.path.expanduser("~"), "shorts-subidas")
SECRETO = os.path.join(CARPETA, os.environ.get("YT_SECRET", "client_secret.json"))  # otro canal: YT_SECRET=client_secret_canal2.json
TOKEN = os.path.join(CARPETA, os.environ.get("YT_TOKEN", "token.json"))  # otro canal: YT_TOKEN=token_canal2.json
SCOPES = ["https://www.googleapis.com/auth/youtube.upload", "https://www.googleapis.com/auth/youtube"]
ZONA = os.environ.get("YT_ZONA", "America/New_York")  # ajusta solo el horario de verano; en Windows: pip install tzdata


def credenciales(forzar_login=False):
    cred = None
    if os.path.exists(TOKEN) and not forzar_login:
        cred = Credentials.from_authorized_user_file(TOKEN, SCOPES)
        if cred and cred.expired and cred.refresh_token:
            try:
                cred.refresh(Request())
            except RefreshError:
                sys.exit("El permiso vencio (pasa cada 7 dias en modo Prueba). Corre: PY subir_youtube.py login")
    if not cred or not cred.valid:
        if not os.path.exists(SECRETO):
            sys.exit(f"Falta {SECRETO}: descargalo de Google Cloud (Clientes > App de escritorio).")
        flujo = InstalledAppFlow.from_client_secrets_file(SECRETO, SCOPES)
        cred = flujo.run_local_server(port=0, prompt="consent")
        with open(TOKEN, "w", encoding="utf-8") as f:
            f.write(cred.to_json())
    return cred


def yt():
    return build("youtube", "v3", credentials=credenciales())


def textos(fuente):
    """Saca titulo y descripcion de un SCRIPT.md (primer '# ' y la seccion '## Descripcion')."""
    t = open(fuente, encoding="utf-8-sig").read()  # -sig: quita el BOM que deja PowerShell
    if not fuente.lower().endswith(".md"):
        lineas = t.strip().split("\n", 1)
        return lineas[0].strip(), (lineas[1].strip() if len(lineas) > 1 else "")
    titulo = re.search(r"^# (.+)$", t, re.M).group(1).strip()
    titulo = re.sub(r"\s*\((TikTok[^)]*)\)\s*$", "", titulo)
    m = re.search(r"^## Descripci[oó]n[^\n]*\n(.*?)(?=^## |\Z)", t, re.M | re.S)
    desc = m.group(1).strip() if m else ""
    return titulo[:100], desc[:4900]


def subir(video, fuente, programar=None, miniatura=None):
    titulo, desc = textos(fuente)
    # Voz de IA: se declara siempre (guia de nichos 2026: la IA no declarada cuenta como contenido reciclado)
    estado = {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}
    if programar:
        cuando = dt.datetime.fromisoformat(programar)
        if cuando.tzinfo is None:
            cuando = cuando.replace(tzinfo=ZoneInfo(ZONA))
        estado["publishAt"] = cuando.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    # categoria: 17 = Deportes, 27 = Educacion (cambiala segun tu canal)
    categoria = os.environ.get("YT_CATEGORIA", "27")
    cuerpo = {"snippet": {"title": titulo, "description": desc, "categoryId": categoria,
                          "defaultLanguage": "es", "defaultAudioLanguage": "es"},
              "status": estado}
    s = yt()
    pedido = s.videos().insert(part="snippet,status", body=cuerpo,
                               media_body=MediaFileUpload(video, chunksize=8 * 1024 * 1024, resumable=True))
    resp = None
    while resp is None:
        prog, resp = pedido.next_chunk()
        if prog:
            print(f"  subiendo… {int(prog.progress() * 100)} %")
    vid = resp["id"]
    print("SUBIDO EN PRIVADO:", titulo)
    print("  id:", vid, "->", f"https://youtu.be/{vid}")
    if programar:
        print("  PROGRAMADO para:", cuando.strftime("%Y-%m-%d %H:%M"), f"({cuando.tzname()})")
    if miniatura:
        try:
            s.thumbnails().set(videoId=vid, media_body=MediaFileUpload(miniatura)).execute()
            print("  miniatura puesta")
        except Exception as e:  # los Shorts a veces no aceptan miniatura por API
            print("  miniatura NO se pudo poner por API (ponla desde la app):", str(e)[:150])
    return vid


def publicar(vid):
    s = yt()
    s.videos().update(part="status", body={"id": vid, "status": {
        "privacyStatus": "public", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}}).execute()
    print("PUBLICO:", f"https://youtu.be/{vid}")


def estado(vid):
    r = yt().videos().list(part="status,snippet", id=vid).execute()["items"]
    if not r:
        sys.exit("No encuentro ese video en el canal.")
    st = r[0]["status"]
    print(r[0]["snippet"]["title"], "|", st.get("privacyStatus"), "| programado:", st.get("publishAt", "-"),
          "| subida:", st.get("uploadStatus"))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "login":
        credenciales(forzar_login=True)
        canal = yt().channels().list(part="snippet", mine=True).execute()["items"]
        print("Conectado al canal:", canal[0]["snippet"]["title"] if canal else "(sin canal)")
    elif a[0] == "subir":
        prog = a[a.index("--programar") + 1] if "--programar" in a else None
        mini = a[a.index("--miniatura") + 1] if "--miniatura" in a else None
        subir(a[1], a[2], prog, mini)
    elif a[0] == "publicar":
        publicar(a[1])
    elif a[0] == "estado":
        estado(a[1])
    elif a[0] == "miniatura":   # cambia la miniatura de un video ya subido: miniatura <video_id> <imagen>
        yt().thumbnails().set(videoId=a[1], media_body=MediaFileUpload(a[2])).execute()
        print("miniatura cambiada:", f"https://youtu.be/{a[1]}")
    else:
        sys.exit(__doc__)
