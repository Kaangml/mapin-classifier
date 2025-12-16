#!/bin/bash
# Quick Status Check Script

echo "============================================"
echo "Mapin Classifier - Status Check"
echo "============================================"
echo ""

# Check if process is running
if pgrep -f "python.*app.py" > /dev/null; then
    echo "✅ Application Status: RUNNING"
    PID=$(pgrep -f "python.*app.py")
    echo "   Process ID: $PID"
    
    # Memory usage
    MEM=$(ps -p $PID -o %mem --no-headers)
    echo "   Memory Usage: ${MEM}%"
else
    echo "❌ Application Status: NOT RUNNING"
    echo ""
    echo "Start with: ./scripts/run.sh"
    exit 1
fi

echo ""

# Check if port is listening
if lsof -i :7860 > /dev/null 2>&1; then
    echo "✅ Server Port: 7860 (LISTENING)"
else
    echo "❌ Server Port: Not listening"
fi

echo ""

# Check server response
HTTP_STATUS=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:7860 2>/dev/null)
if [ "$HTTP_STATUS" = "200" ]; then
    echo "✅ Server Response: HTTP $HTTP_STATUS OK"
    RESPONSE_TIME=$(curl -s -o /dev/null -w "%{time_total}s" http://localhost:7860 2>/dev/null)
    echo "   Response Time: $RESPONSE_TIME"
else
    echo "⚠️  Server Response: HTTP $HTTP_STATUS"
fi

echo ""

# Check model file
if [ -f "models/best_model.pth" ]; then
    MODEL_SIZE=$(du -h models/best_model.pth | cut -f1)
    if [ "$MODEL_SIZE" = "0" ]; then
        echo "⚠️  Model File: Empty (0 bytes)"
        echo "   Please add your trained model!"
    else
        echo "✅ Model File: $MODEL_SIZE"
    fi
else
    echo "❌ Model File: Not found"
fi

echo ""

# Check logs
if [ -f "logs/app.log" ]; then
    LOG_SIZE=$(du -h logs/app.log | cut -f1)
    LAST_LOG=$(tail -1 logs/app.log 2>/dev/null)
    echo "✅ Application Log: $LOG_SIZE"
    echo "   Last entry: $LAST_LOG"
else
    echo "⚠️  Application Log: Not found"
fi

echo ""
echo "============================================"
echo "Access URL: http://localhost:7860"
echo "============================================"
echo ""

# Quick actions
echo "Quick Actions:"
echo "  View logs:  tail -f logs/app.log"
echo "  Stop app:   kill $PID"
echo "  Restart:    ./scripts/run.sh"
echo ""
