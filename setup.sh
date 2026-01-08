#!/bin/bash

# Quick setup script for SVD Image-to-Video

echo "🚀 SVD Image-to-Video Setup"
echo "============================"

# Check Python version
PYTHON_CMD="python3.11"
if ! command -v $PYTHON_CMD &> /dev/null; then
    PYTHON_CMD="python3"
    echo "⚠️  Python 3.11 not found, using $PYTHON_CMD"
fi

PYTHON_VERSION=$($PYTHON_CMD --version | cut -d' ' -f2 | cut -d'.' -f1,2)
echo "📍 Python version: $PYTHON_VERSION"

if [[ "$PYTHON_VERSION" > "3.12" ]]; then
    echo "❌ PyTorch requires Python 3.10-3.12. Please install Python 3.11:"
    echo "   brew install python@3.11  # macOS"
    echo "   Or download from: https://www.python.org/downloads/"
    exit 1
fi

# Create virtual environment
echo "📦 Creating virtual environment..."
$PYTHON_CMD -m venv .venv

# Activate and install
echo "📥 Installing dependencies..."
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "To run the application:"
echo "  source .venv/bin/activate"
echo "  python app.py"
echo ""
echo "Or use the CLI:"
echo "  python cli.py <image_path>"
