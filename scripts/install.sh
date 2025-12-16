#!/bin/bash
# Mapin Classifier Installation Script
# Supports both pip and uv for faster installation

set -e

echo "=========================================="
echo "Mapin Classifier - Installation Script"
echo "=========================================="
echo ""

# Check Python version
PYTHON_VERSION=$(python3 --version 2>&1 | grep -oP '(?<=Python )\d+\.\d+')
REQUIRED_VERSION="3.9"

if [ "$(printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" != "$REQUIRED_VERSION" ]; then
    echo "Error: Python $REQUIRED_VERSION or higher is required (found $PYTHON_VERSION)"
    exit 1
fi

echo "✓ Python version: $PYTHON_VERSION"

# Detect if uv is available
if command -v uv &> /dev/null; then
    echo "✓ uv detected - using fast installation"
    USE_UV=true
else
    echo "! uv not found - using pip (install uv for faster package installation)"
    echo "  Install uv: curl -LsSf https://astral.sh/uv/install.sh | sh"
    USE_UV=false
fi

echo ""

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip wheel setuptools

# Install dependencies
echo ""
echo "Installing dependencies..."

if [ "$USE_UV" = true ]; then
    # Install with uv for speed
    echo "Using uv for fast installation..."
    uv pip install -r requirements.txt
else
    # Install with pip
    echo "Using pip for installation..."
    pip install -r requirements.txt
fi

echo ""
echo "✓ All dependencies installed successfully"

# Create necessary directories
echo ""
echo "Creating necessary directories..."
mkdir -p logs models

# Copy model file if it exists in parent directory
if [ -f "../best_model.pth" ]; then
    echo "Copying model checkpoint..."
    cp ../best_model.pth models/
    echo "✓ Model checkpoint copied to models/"
fi

# Create .env from example if it doesn't exist
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "✓ Created .env file from template"
    echo "  Please review and update .env file with your settings"
else
    echo "✓ .env file already exists"
fi

echo ""
echo "=========================================="
echo "Installation Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "  1. Ensure your model file is in: ./models/best_model.pth"
echo "  2. Review configuration: ./config/config.yaml"
echo "  3. Activate environment: source venv/bin/activate"
echo "  4. Run the app: ./scripts/run.sh"
echo ""
