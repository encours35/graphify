#!/usr/bin/env python3
"""
Graphify auto-update daemon — READ-ONLY (ne touche JAMAIS au vault git).

Surveille ~/.hermes/'Obsidian Vault' avec watchdog. À chaque modif .md, régénère :
  - ~/graphify/output/graph.html   (visualisable)
  - ~/graphify/output/graph.json   (requêtable par le skill graph-first-recall)

Aucune écriture dans le vault. Dérivation de la sortie vers ~/graphify/output/.

Usage:
  python3 auto_update_ro.py              # foreground (Ctrl+C pour stopper)
  python3 auto_update_ro.py --once       # une seule passe, puis quitte
"""
import os
import sys
import time
import subprocess

try:
    from watchdog.observers import Observer
    from watchdog.events import FileSystemEventHandler
except ImportError:
    print("⚠️ watchdog manquant: pip3 install watchdog")
    sys.exit(1)

HOME = os.path.expanduser("~")
VAULT = os.path.join(HOME, ".hermes", "Obsidian Vault")
UPDATE_SCRIPT = os.path.join(HOME, "graphify", "src", "update_graph_html.py")
GRAPH_HTML = os.path.join(HOME, "graphify", "output", "graph.html")
GRAPH_JSON = os.path.join(HOME, "graphify", "output", "graph.json")
DEBOUNCE = 3  # secondes

import re


def regen_json():
    """Ré-extrait graph.json depuis graph.html fraîchement généré."""
    try:
        html = open(GRAPH_HTML, encoding="utf-8").read()
        m = re.search(r'const graphData\s*=\s*(\{.*?\});', html, re.S)
        if not m:
            return
        import json
        data = json.loads(m.group(1))
        with open(GRAPH_JSON, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
        print(f"    graph.json régénéré: {len(data['nodes'])} nœuds, {len(data['edges'])} arêtes")
    except Exception as e:
        print(f"    (json extract skip: {e})")


def run_update():
    r = subprocess.run([sys.executable, UPDATE_SCRIPT, VAULT],
                       capture_output=True, text=True)
    if r.returncode == 0:
        print(r.stdout.strip())
        regen_json()
    else:
        print(f"    update échoué: {r.stderr.strip()}")


class Handler(FileSystemEventHandler):
    def __init__(self):
        self.last = 0

    def _maybe(self):
        now = time.time()
        if now - self.last < DEBOUNCE:
            return
        self.last = now
        print(f"\n[{time.strftime('%H:%M:%S')}] changement détecté → refresh graphe (read-only)")
        run_update()

    def on_modified(self, event):
        if event.src_path.endswith('.md'):
            self._maybe()

    def on_created(self, event):
        if event.src_path.endswith('.md'):
            self._maybe()

    def on_deleted(self, event):
        if event.src_path.endswith('.md'):
            self._maybe()


def main():
    if "--once" in sys.argv:
        print("Passe unique (read-only)…")
        run_update()
        return
    print("=" * 50)
    print("Graphify auto-update (READ-ONLY) — surveille le vault")
    print("=" * 50)
    print(f"  vault surveillé : {VAULT}")
    print(f"  sortie graphe   : {os.path.join(HOME, 'graphify', 'output')}")
    print(f"  débounce        : {DEBOUNCE}s   (aucune écriture dans le vault)")
    print("=" * 50)
    handler = Handler()
    observer = Observer()
    observer.schedule(handler, VAULT, recursive=True)
    observer.start()
    print("Premier refresh…")
    run_update()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nArrêt…")
        observer.stop()
    observer.join()


if __name__ == "__main__":
    main()
