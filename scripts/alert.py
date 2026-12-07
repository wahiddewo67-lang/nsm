#!/usr/bin/env python3
import json, os, subprocess, time

TOKEN = os.environ["TOKEN"]
CHAT = os.environ["CHAT_ID"]
LOG = "/var/log/suricata/eve.json"
last = {}

def send(text):
    subprocess.run(["curl", "-4", "-s", "-m", "10",
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        "-d", f"chat_id={CHAT}", "--data-urlencode", f"text={text}"],
        stdout=subprocess.DEVNULL)

p = subprocess.Popen(["tail", "-n0", "-F", LOG], stdout=subprocess.PIPE, text=True)
for line in p.stdout:
    try:
        e = json.loads(line)
    except Exception:
        continue
    if e.get("event_type") != "alert":
        continue
    a = e["alert"]
    if not (1000000 <= a.get("signature_id", 0) < 2000000):
        continue
    key = (a["signature"], e.get("src_ip"))
    if time.time() - last.get(key, 0) < 3:
        continue
    last[key] = time.time()
    send(f'🚨 {a["signature"]}\n{e.get("src_ip")} → {e.get("dest_ip")}\nSeverity: {a.get("severity")}')
