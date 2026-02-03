#!/bin/bash
set -e
# Local app start/stop/status helper using ./scripts/run.sh
# Usage: ./scripts/local.sh start|stop|status|logs

PIDFILE=".run.pid"

case "$1" in
  start)
    if [ -f "$PIDFILE" ] && kill -0 "$(cat $PIDFILE)" 2>/dev/null; then
      echo "Already running (pid $(cat $PIDFILE))"
      exit 0
    fi
    nohup ./scripts/run.sh > logs/run.out 2>&1 &
    echo $! > "$PIDFILE"
    echo "Started (pid $(cat $PIDFILE))"
    ;;
  stop)
    if [ -f "$PIDFILE" ]; then
      PID=$(cat "$PIDFILE")
      if kill "$PID" 2>/dev/null; then
        rm -f "$PIDFILE"
        echo "Stopped (pid $PID)"
      else
        echo "Failed to kill pid $PID — falling back to pkill"
        pkill -f "python app.py" || true
      fi
    else
      pkill -f "python app.py" || true
      echo "Stopped (pkill)"
    fi
    ;;
  status)
    if [ -f "$PIDFILE" ] && kill -0 "$(cat $PIDFILE)" 2>/dev/null; then
      echo "Running (pid $(cat $PIDFILE))"
    else
      echo "Not running"
    fi
    ;;
  logs)
    tail -f logs/run.out
    ;;
  *)
    echo "Usage: $0 start|stop|status|logs"
    exit 2
    ;;
esac
