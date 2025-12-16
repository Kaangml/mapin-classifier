#!/bin/bash
# Mapin Classifier Run Script
# Launches the Gradio application

set -e

echo "=========================================="
echo "Mapin Classifier - Starting Application"
echo "=========================================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Error: Virtual environment not found!"
    echo "Please run ./scripts/install.sh first"
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Check if model exists
MODEL_PATH="./models/best_model.pth"
if [ ! -f "$MODEL_PATH" ]; then
    echo "Warning: Model file not found at $MODEL_PATH"
    echo "Please place your model checkpoint in the models/ directory"
    exit 1
fi

echo "✓ Model checkpoint found"

# Run the application
echo ""
echo "Starting Gradio application..."
echo "Press Ctrl+C to stop"
echo ""

python app.py
