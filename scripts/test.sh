#!/bin/bash
# Quick Test Script - Verify Installation

set -e

echo "=========================================="
echo "Mapin Classifier - Installation Test"
echo "=========================================="
echo ""

# Test 1: Check Python
echo "[1/6] Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo "✓ $PYTHON_VERSION"
else
    echo "✗ Python not found"
    exit 1
fi

# Test 2: Check Virtual Environment
echo ""
echo "[2/6] Checking virtual environment..."
if [ -d "venv" ]; then
    echo "✓ Virtual environment exists"
else
    echo "✗ Virtual environment not found - run ./scripts/install.sh"
    exit 1
fi

# Test 3: Check Dependencies
echo ""
echo "[3/6] Checking Python packages..."
source venv/bin/activate
REQUIRED_PACKAGES=("torch" "gradio" "timm" "PIL" "numpy" "yaml")
ALL_INSTALLED=true

for pkg in "${REQUIRED_PACKAGES[@]}"; do
    if python -c "import $pkg" 2>/dev/null; then
        echo "  ✓ $pkg"
    else
        echo "  ✗ $pkg not installed"
        ALL_INSTALLED=false
    fi
done

if [ "$ALL_INSTALLED" = false ]; then
    echo "✗ Some packages missing - run ./scripts/install.sh"
    exit 1
fi

# Test 4: Check Configuration
echo ""
echo "[4/6] Checking configuration files..."
if [ -f "config/config.yaml" ]; then
    echo "✓ config.yaml found"
else
    echo "✗ config.yaml missing"
    exit 1
fi

# Test 5: Check Model
echo ""
echo "[5/6] Checking model checkpoint..."
if [ -f "models/best_model.pth" ]; then
    SIZE=$(du -h models/best_model.pth | cut -f1)
    if [ "$SIZE" = "0" ]; then
        echo "⚠ Model file exists but is empty (0 bytes)"
        echo "  Please place your actual trained model in models/best_model.pth"
    else
        echo "✓ Model checkpoint found ($SIZE)"
    fi
else
    echo "⚠ Model checkpoint not found"
    echo "  Please place your model in models/best_model.pth"
fi

# Test 6: Test Import
echo ""
echo "[6/6] Testing application imports..."
if python -c "from src.config_loader import get_config; from src.model import ModelInference" 2>/dev/null; then
    echo "✓ Application modules import successfully"
else
    echo "✗ Import error - check installation"
    exit 1
fi

echo ""
echo "=========================================="
echo "Installation Test Complete!"
echo "=========================================="
echo ""

if [ -f "models/best_model.pth" ] && [ "$(du -b models/best_model.pth | cut -f1)" -gt "0" ]; then
    echo "✓ System is ready to run!"
    echo ""
    echo "Start the application with:"
    echo "  ./scripts/run.sh"
else
    echo "⚠ Almost ready!"
    echo ""
    echo "Next step:"
    echo "  1. Place your trained model in: models/best_model.pth"
    echo "  2. Then run: ./scripts/run.sh"
fi
echo ""
