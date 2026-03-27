
#!/bin/bash
# Interactive Image to WebP Converter Launcher
# Makes the virtual environment activation and script running seamless

set -e  # Exit on any error

echo ""
echo "🎨 IMAGE TO WEBP CONVERTER - Starting..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please run: bash setup.sh"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Run the interactive converter
python interactive_converter.py

# Deactivate when done
deactivate
