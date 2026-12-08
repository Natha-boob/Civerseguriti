import re, time
from flask import Flask, Response
app = Flask(__name__)
LOG = "/var/log/auth.log"
PAT = re.compile(
    r"(Accepted|Failed) password for "
    r"(?:invalid user )?(\S+) from "
    r"(\d+\.\d+\.\d+\.\d+)")
PAGINA = """<!doctype html>
<html><head><meta charset="utf-8">
<title>Monitor SSH</title></head><body>
<h1>Intentos de conexion SSH</h1>
<table border="1" cellpadding="6">
<tr><th>IP</th><th>Fallidos</th>
<th>Exitosos</th><th>Total</th></tr>
%s
</table>
<h2>Actividad en vivo</h2>
<pre id="log" style="height:200px;overflow:auto;
background:#111;color:#0f0;padding:8px"></pre>
<script>
const box = document.getElementById("log");
const es = new EventSource("/stream");
es.onmessage = e => {
  box.textContent += e.data + "\\n";
  box.scrollTop = box.scrollHeight;
};
</script>
</body></html>"""
def resumen():
    data = {}
    with open(LOG, errors="ignore") as f:
        for line in f:
            m = PAT.search(line)
            if not m:
                continue
            res, user, ip = m.groups()
            d = data.setdefault(ip, {"ok": 0, "fail": 0})
            if res == "Accepted":
                d["ok"] += 1
            else:
                d["fail"] += 1
    return data
@app.route("/")
def index():
    orden = sorted(resumen().items(),
                   key=lambda x: -(x[1]["ok"] + x[1]["fail"]))
    filas = ""
    for ip, d in orden:
        total = d["ok"] + d["fail"]
        filas += ("<tr><td>%s</td><td>%s</td>"
                  "<td>%s</td><td>%s</td></tr>"
                  % (ip, d["fail"], d["ok"], total))
    return PAGINA % filas
@app.route("/stream")
def stream():
    def gen():
        with open(LOG, errors="ignore") as f:
            f.seek(0, 2)
            while True:
                line = f.readline()
                if not line:
                    time.sleep(1)
                    continue
                if PAT.search(line):
                    yield "data: %s\n\n" % line.strip()
    return Response(gen(), mimetype="text/event-stream")
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, threaded=True)
