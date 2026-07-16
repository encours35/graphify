#!/bin/bash
# Contrôle du daemon Graphify auto-update (READ-ONLY, surveille le vault).
# Usage: ~/graphify/daemon.sh {start|stop|status|restart}
set -e
DAEMON=~/graphify/auto_update_ro.py
PIDFILE=~/graphify/.graphify_daemon.pid
LOG=~/graphify/daemon.log

start() {
  if [ -f "$PIDFILE" ] && kill -0 "$(cat "$PIDFILE")" 2>/dev/null; then
    echo "Déjà actif (pid $(cat "$PIDFILE"))"
    return
  fi
  echo "Démarrage du daemon Graphify (read-only)…"
  nohup python3 "$DAEMON" > "$LOG" 2>&1 &
  echo $! > "$PIDFILE"
  sleep 2
  if kill -0 "$(cat "$PIDFILE")" 2>/dev/null; then
    echo "✅ Actif (pid $(cat "$PIDFILE")) — surveille ~/.hermes/'Obsidian Vault'"
  else
    echo "❌ Échec de démarrage — voir $LOG"
  fi
}

stop() {
  if [ -f "$PIDFILE" ] && kill -0 "$(cat "$PIDFILE")" 2>/dev/null; then
    kill "$(cat "$PIDFILE")" && echo "✅ Arrêté (pid $(cat "$PIDFILE"))"
    rm -f "$PIDFILE"
  else
    echo "Non actif"
  fi
}

status() {
  if [ -f "$PIDFILE" ] && kill -0 "$(cat "$PIDFILE")" 2>/dev/null; then
    echo "● Actif (pid $(cat "$PIDFILE"))"
    tail -3 "$LOG"
  else
    echo "○ Inactif"
  fi
}

case "${1:-status}" in
  start)   start ;;
  stop)    stop ;;
  restart) stop; sleep 1; start ;;
  status)  status ;;
  *) echo "Usage: $0 {start|stop|status|restart}" ;;
esac
