from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os,json,secrets,urllib.request,urllib.error,webbrowser,threading,subprocess
ROOT=Path(__file__).resolve().parent.parent; PWA=ROOT/"pwa"; CFGFILE=ROOT/"jarvis_config.json"; HOST="127.0.0.1"; PORT=8765
def config():
    if CFGFILE.exists():
        try:return json.loads(CFGFILE.read_text(encoding="utf-8"))
        except Exception:pass
    d={"token":secrets.token_urlsafe(32),"model":os.environ.get("JARVIS_MODEL","gpt-5.4-mini")}
    CFGFILE.write_text(json.dumps(d,indent=2),encoding="utf-8");return d
CFG=config()
APPS={"chrome":[r"C:\Program Files\Google\Chrome\Application\chrome.exe",r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"],"discord":[os.path.expandvars(r"%LOCALAPPDATA%\Discord\Update.exe")],"spotify":[os.path.expandvars(r"%APPDATA%\Spotify\Spotify.exe"),os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WindowsApps\Spotify.exe")],"steam":[r"C:\Program Files (x86)\Steam\steam.exe",r"C:\Program Files\Steam\steam.exe"],"explorer":[r"C:\Windows\explorer.exe"],"settings":["ms-settings:"]}
def launch(a):
    if a not in APPS:return False,"App nicht freigegeben."
    if a=="settings":os.startfile("ms-settings:");return True,"Windows-Einstellungen geöffnet."
    if a=="discord":
        for p in APPS[a]:
            if os.path.isfile(p):subprocess.Popen([p,"--processStart","Discord.exe"]);return True,"Discord wird gestartet."
    for p in APPS[a]:
        p=os.path.expandvars(p)
        if os.path.isfile(p):os.startfile(p);return True,a.capitalize()+" wird gestartet."
    if a=="explorer":os.startfile("explorer.exe");return True,"Datei-Explorer geöffnet."
    return False,a.capitalize()+" nicht am Standardpfad gefunden."
class H(SimpleHTTPRequestHandler):
    def __init__(self,*a,**kw):super().__init__(*a,directory=str(PWA),**kw)
    def out(self,n,d):
        b=json.dumps(d,ensure_ascii=False).encode();self.send_response(n);self.send_header("Content-Type","application/json; charset=utf-8");self.send_header("Cache-Control","no-store");self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
    def auth(self):return secrets.compare_digest(self.headers.get("X-Jarvis-Token",""),CFG["token"])
    def do_GET(self):
        if self.path=="/api/config":self.out(200,{"token":CFG["token"],"model":CFG["model"]});return
        super().do_GET()
    def do_POST(self):
        if not self.auth():self.out(401,{"error":"Nicht autorisiert"});return
        try:
            n=int(self.headers.get("Content-Length","0"))
            if n>20000:self.out(413,{"error":"Anfrage zu groß"});return
            d=json.loads(self.rfile.read(n).decode())
        except Exception:self.out(400,{"error":"Ungültige Anfrage"});return
        if self.path=="/api/action":
            ok,msg=launch(str(d.get("app","")).lower());self.out(200 if ok else 404,{"ok":ok,"message":msg});return
        if self.path=="/api/chat":
            key=os.environ.get("OPENAI_API_KEY","").strip()
            if not key:self.out(503,{"error":"OPENAI_API_KEY fehlt. Setup erneut starten."});return
            msg=str(d.get("message","")).strip()[:4000];hist=d.get("history",[]);lines=[]
            if isinstance(hist,list):
                for x in hist[-8:]:
                    if isinstance(x,dict):lines.append(("DU: " if x.get("role")=="user" else "JARVIS: ")+str(x.get("content",""))[:1200])
            lines.append("DU: "+msg)
            body={"model":CFG["model"],"instructions":"Du bist JARVIS, ein hilfreicher deutschsprachiger KI-Assistent. Beantworte Fragen klar und ehrlich. Behaupte keine PC-Aktion, die nicht vom lokalen Agenten bestätigt wurde. Im ULTRON-Modus darfst du futuristischer klingen, bleibe respektvoll.","input":"\n".join(lines),"max_output_tokens":700}
            req=urllib.request.Request("https://api.openai.com/v1/responses",data=json.dumps(body).encode(),headers={"Authorization":"Bearer "+key,"Content-Type":"application/json"},method="POST")
            try:
                with urllib.request.urlopen(req,timeout=60) as r:res=json.loads(r.read().decode())
                ans=res.get("output_text","")
                if not ans:ans="\n".join(c.get("text","") for o in res.get("output",[]) for c in o.get("content",[]) if c.get("type")=="output_text")
                self.out(200,{"answer":ans or "Keine Antwort erhalten."})
            except urllib.error.HTTPError as e:self.out(502,{"error":"API-Fehler "+str(e.code)+": "+e.read().decode("utf-8","replace")[:600]})
            except Exception as e:self.out(502,{"error":"KI-Verbindung fehlgeschlagen: "+str(e)})
            return
        self.out(404,{"error":"Endpunkt unbekannt"})
    def log_message(self,fmt,*args):print("[JARVIS] "+fmt%args)
if __name__=="__main__":
    print("JARVIS lokal: http://127.0.0.1:8765 – Beenden mit STRG+C")
    threading.Timer(1,lambda:webbrowser.open("http://127.0.0.1:8765")).start()
    try:ThreadingHTTPServer((HOST,PORT),H).serve_forever()
    except KeyboardInterrupt:print("JARVIS beendet")
