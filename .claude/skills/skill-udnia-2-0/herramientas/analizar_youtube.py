"""Lee las estadisticas de YouTube Studio (retencion, fuentes de trafico, suscriptores por video).

Solo LEE: no sube, no cambia ni publica nada. Usa la misma app de Google Cloud que subir_youtube.py
(client_secret.json) pero con su PROPIO permiso de solo lectura, token_analytics.json, en
%USERPROFILE%\\shorts-subidas\\ (fuera de OneDrive; nunca se comparte). Asi no toca el permiso de subir.
Requisito (una vez): "YouTube Analytics API" activada en el proyecto de Google Cloud.

Uso (PY = Python del kit):
  PY analizar_youtube.py login              una vez (y cada 7 dias mientras la app siga en modo Prueba)
  PY analizar_youtube.py resumen [dias]     todos los videos: vistas, % visto, duracion vista, subs, likes
  PY analizar_youtube.py video <id> [dias]  un video: vistas por dia, de donde vienen y curva de retencion
"""
import datetime as dt
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
try:  # certificados de Windows (el antivirus intercepta HTTPS)
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass
from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

CARPETA = os.path.join(os.path.expanduser("~"), "shorts-subidas")
SECRETO = os.path.join(CARPETA, "client_secret.json")
TOKEN = os.path.join(CARPETA, "token_analytics.json")
SCOPES = ["https://www.googleapis.com/auth/yt-analytics.readonly",
          "https://www.googleapis.com/auth/youtube.readonly"]
INICIO_CANAL = "2024-01-01"

FUENTES = {"SHORTS": "feed de Shorts", "YT_SEARCH": "busqueda", "SUBSCRIBER": "suscriptores",
           "RELATED_VIDEO": "videos sugeridos", "BROWSE": "inicio", "EXT_URL": "fuera de YouTube",
           "YT_CHANNEL": "tu canal", "NO_LINK_OTHER": "directo/otros", "PLAYLIST": "listas",
           "NOTIFICATION": "notificaciones", "YT_OTHER_PAGE": "otras paginas de YouTube",
           "HASHTAGS": "hashtags", "SOUND_PAGE": "pagina del sonido"}


def credenciales(forzar_login=False):
    cred = None
    if os.path.exists(TOKEN) and not forzar_login:
        cred = Credentials.from_authorized_user_file(TOKEN, SCOPES)
        if cred and cred.expired and cred.refresh_token:
            try:
                cred.refresh(Request())
            except RefreshError:
                sys.exit("El permiso de lectura vencio (cada 7 dias en modo Prueba). Corre: PY analizar_youtube.py login")
    if not cred or not cred.valid:
        if forzar_login is False and not os.path.exists(TOKEN):
            sys.exit("Falta el permiso de lectura. Corre una vez (frente a la PC): PY analizar_youtube.py login")
        flujo = InstalledAppFlow.from_client_secrets_file(SECRETO, SCOPES)
        cred = flujo.run_local_server(port=0, prompt="consent")
        with open(TOKEN, "w", encoding="utf-8") as f:
            f.write(cred.to_json())
    return cred


def servicios():
    c = credenciales()
    return build("youtubeAnalytics", "v2", credentials=c), build("youtube", "v3", credentials=c)


def consulta(an, **kw):
    hoy = dt.date.today().isoformat()
    kw.setdefault("startDate", INICIO_CANAL)
    kw.setdefault("endDate", hoy)
    try:
        r = an.reports().query(ids="channel==MINE", **kw).execute()
    except HttpError as e:
        if "accessNotConfigured" in str(e) or "has not been used" in str(e):
            sys.exit("Falta activar 'YouTube Analytics API' en Google Cloud (proyecto de las subidas).")
        raise
    cols = [h["name"] for h in r.get("columnHeaders", [])]
    return [dict(zip(cols, fila)) for fila in r.get("rows", [])]


def desde(dias):
    return (dt.date.today() - dt.timedelta(days=int(dias))).isoformat() if dias else INICIO_CANAL


def titulos(yt, ids):
    out = {}
    for i in range(0, len(ids), 50):
        for v in yt.videos().list(part="snippet,contentDetails", id=",".join(ids[i:i + 50])).execute()["items"]:
            m = re.match(r"PT(?:(\d+)M)?(?:(\d+)S)?", v["contentDetails"]["duration"])
            dur = int(m.group(1) or 0) * 60 + int(m.group(2) or 0) if m else 0
            out[v["id"]] = (v["snippet"]["title"], dur, v["snippet"]["publishedAt"][:10])
    return out


def resumen(dias=None):
    an, yt = servicios()
    filas = consulta(an, startDate=desde(dias), dimensions="video", sort="-views", maxResults=50,
                     metrics="views,averageViewPercentage,averageViewDuration,subscribersGained,likes,shares,comments")
    info = titulos(yt, [f["video"] for f in filas])
    print(f"{'vistas':>7} {'%visto':>6} {'seg':>4} {'subs':>4} {'likes':>5} {'like%':>5}  publicado  titulo")
    for f in filas:
        t, dur, pub = info.get(f["video"], ("?", 0, "?"))
        lk = 100 * f["likes"] / max(f["views"], 1)
        print(f"{f['views']:>7} {f['averageViewPercentage']:>6.1f} {f['averageViewDuration']:>4.0f} "
              f"{f['subscribersGained']:>4} {f['likes']:>5} {lk:>5.1f}  {pub}  {t[:55]}  [{f['video']}]")


def video(vid, dias=None):
    an, yt = servicios()
    t, dur, pub = titulos(yt, [vid]).get(vid, ("?", 0, "?"))
    ini = desde(dias) if dias else pub
    print(f"== {t}  ({dur} s, publicado {pub})")
    tot = consulta(an, startDate=ini, filters=f"video=={vid}",
                   metrics="views,averageViewPercentage,averageViewDuration,subscribersGained,likes,shares,comments")
    if tot:
        f = tot[0]
        print(f"Total: {f['views']} vistas | {f['averageViewPercentage']:.1f} % visto | {f['averageViewDuration']:.0f} s "
              f"| +{f['subscribersGained']} subs | {f['likes']} likes | {f['shares']} compartidos")
    print("\nVistas por dia:")
    for f in consulta(an, startDate=ini, dimensions="day", filters=f"video=={vid}", sort="day",
                      metrics="views,subscribersGained"):
        print(f"  {f['day']}  {f['views']:>6}  +{f['subscribersGained']} subs")
    print("\nDe donde vienen las vistas:")
    fuentes = consulta(an, startDate=ini, dimensions="insightTrafficSourceType", filters=f"video=={vid}",
                       sort="-views", metrics="views")
    total = sum(f["views"] for f in fuentes) or 1
    for f in fuentes:
        n = f["insightTrafficSourceType"]
        print(f"  {FUENTES.get(n, n):<26} {f['views']:>6}  ({100 * f['views'] / total:.0f} %)")
    print("\nRetencion (que parte de la gente sigue viendo en cada segundo; >100 % = repeticiones):")
    curva = consulta(an, startDate=ini, dimensions="elapsedVideoTimeRatio", filters=f"video=={vid}",
                     metrics="audienceWatchRatio,relativeRetentionPerformance")
    if not curva:
        print("  (YouTube aun no tiene curva para este video)")
        return
    peor, prev = None, None
    for f in curva:
        r = f["elapsedVideoTimeRatio"]
        w = f["audienceWatchRatio"]
        if prev is not None and (peor is None or prev[1] - w > peor[2]):
            peor = (prev[0], r, prev[1] - w)
        prev = (r, w)
        if round(r * 100) % 5 == 0:
            rel = f["relativeRetentionPerformance"]
            print(f"  seg {r * dur:5.1f}  {100 * w:5.0f} %   vs. videos parecidos: {rel:.2f}")
    if peor:
        print(f"\nCaida mas fuerte: entre el seg {peor[0] * dur:.1f} y el {peor[1] * dur:.1f} "
              f"(se va el {100 * peor[2]:.0f} % de la gente). Mira esa frase del guion.")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "login":
        credenciales(forzar_login=True)
        print("Listo: permiso de solo lectura guardado.")
    elif a[0] == "resumen":
        resumen(a[1] if len(a) > 1 else None)
    elif a[0] == "video" and len(a) > 1:
        video(a[1], a[2] if len(a) > 2 else None)
    else:
        sys.exit(__doc__)
