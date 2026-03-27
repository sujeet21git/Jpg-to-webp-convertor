# Image to WebP Converter

Convert JPG, JPEG, and PNG images to WebP format with compression while maintaining quality for web use.

## 🚀 Quick Start (Choose Your Method)

### ⭐ **EASIEST: Interactive Mode (Recommended)**

```bash
bash run.sh
```

This launches a **user-friendly interactive menu** that:
- ✅ Asks for paths step-by-step
- ✅ Shows quality recommendations  
- ✅ Validates all inputs
- ✅ **Real-time progress bar** during conversion
- ✅ **Detailed error messages** if anything fails
- ✅ No command-line knowledge needed!

👉 **See [INTERACTIVE_GUIDE.md](INTERACTIVE_GUIDE.md) for detailed walkthrough**

---

### 🔧 Advanced: Command-Line Mode

If you prefer command-line control:

```bash
source venv/bin/activate

# Single image
python convert_images.py image.jpg
python convert_images.py photo.png --max-width 1000 --quality 85

# Batch convert
python convert_images.py --batch ./images/ --max-width 1000
python convert_images.py --help  # See all options
```

👉 **See [QUICK_START.md](QUICK_START.md) for command-line examples**

---

## 📋 Initial Setup (One-time Only)

Already done! But if you need to set up again:

```bash
bash setup.sh
```

This will:
- Create a local Python virtual environment
- Install Pillow (image processing library)
- Configure everything locally (no system-wide installation)

## 📊 Quality Settings

- **80** (default): Recommended for web - 30-40% smaller
- **90+**: High quality - 15-25% smaller
- **50-70**: Small thumbnails - 60-70% smaller
- **100**: Lossless (very large file size)

## ✨ Key Features

- ✅ Single or batch image conversion
- ✅ Supports JPG, JPEG, PNG formats  
- ✅ Automatic resize with aspect ratio preservation
- ✅ File size reduction calculations
- ✅ Quality control (1-100)
- ✅ Max width resizing (e.g., 1000px for web)
- ✅ Auto RGB conversion for PNG transparency
- ✅ **Real-time progress bar** for batch conversions
- ✅ **Detailed error messages** showing exactly what went wrong
- ✅ Local virtual environment (no system changes)
- ✅ User-friendly interactive mode
- ✅ Advanced command-line mode for power users

## 💾 Typical Results

| Format | Original | WebP (Quality 80) | Savings |
|--------|----------|---|---------|
| JPG (1600x1067) | 500 KB | 250 KB | 50% |
| PNG (1600x1067) | 800 KB | 240 KB | 70% |
| JPG with 1000px resize | 500 KB | 120 KB | 76% |

## 📊 What You'll See During Conversion

### Batch Conversion Example:
```
🔄 Converting 150 image(s) with progress tracking...

Converting |████████████░░░░░░░░░░░░░░| 60/150 [40%] - 45 images/min ETA 02:00
✅ photo_001.jpg → photo_001.webp
✅ photo_002.jpg → photo_002.webp
❌ corrupted_image.png: Cannot open image: file is corrupted
```

- **Real-time progress bar** showing percentage complete
- **✅ Success indicators** for each converted image
- **❌ Error details** showing exactly why a file failed (corrupted, unsupported format, etc.)
- **Automatic retry** on the next image - one error won't stop the batch!

## 📂 Project Structure

```
jpg to webp convert/
├── run.sh                      # ⭐ Start interactive mode
├── interactive_converter.py     # Interactive menu script
├── convert_images.py           # Command-line tool
├── setup.sh                    # Setup local environment
├── requirements.txt            # Dependencies
├── README.md                   # This file
├── INTERACTIVE_GUIDE.md        # Interactive mode guide
├── QUICK_START.md              # Command-line guide
└── venv/                       # Local Python environment
```

## 🆘 Need Help?

- **New user?** → Read [INTERACTIVE_GUIDE.md](INTERACTIVE_GUIDE.md)
- **Command-line user?** → Read [QUICK_START.md](QUICK_START.md)
- **Having issues?**
  - Check file path spelling
  - Verify image format (JPG, PNG, JPEG only)
  - Ensure files are readable
  - **Look at error messages** - they now show exactly what went wrong!
  - Failed conversions won't stop the batch - check the detailed error message and move on

## 📞 Quick Commands

```bash
# Start interactive (easiest!)
bash run.sh

# Or manually
source venv/bin/activate
python interactive_converter.py

# When done
deactivate
```

## 📦 Dependencies

- **Pillow 10.1.0**: Advanced image processing with WebP support
- **tqdm 4.66.1**: Beautiful progress bars and error tracking

All installed locally in `venv/` - no system-wide installation!

---

**Ready to convert? Run: `bash run.sh`** 🎉
