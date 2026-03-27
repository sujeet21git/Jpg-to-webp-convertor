#!/bin/bash

# Setup script for local Python environment
# This creates a virtual environment and installs dependencies locally

echo "🔧 Setting up local Python environment..."

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3 first."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "ℹ️  Virtual environment already exists"
fi

# Activate virtual environment
echo "🚀 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "📦 Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "📝 To use the converter:"
echo "   1. Activate environment: source venv/bin/activate"
echo "   2. Convert single image: python convert_images.py image.jpg"
echo "   3. Batch convert: python convert_images.py --batch ./images/"
echo ""
echo "   For help: python convert_images.py --help"
echo ""
echo "💡 Quality settings:"
echo "   - 80: Recommended for web (good balance)"
echo "   - 90+: High quality but larger file size"
echo "   - 50-70: Very small file size, lower quality"
