# 🎨 Interactive Image to WebP Converter - User Guide

## 🚀 Quick Start (Easiest Way!)

```bash
bash run.sh
```

That's it! The script will guide you through everything step-by-step.

---

## 📋 How It Works

### Step 1: Choose Conversion Type
The script will ask:
```
1️⃣  Single Image Conversion
2️⃣  Batch Directory Conversion
```
- **Single**: Convert one image at a time
- **Batch**: Convert all images in a folder at once

### Step 2: Select Input
- **For Single**: Enter the path to your image file
  - Example: `~/Downloads/photo.jpg`
  - Example: `./MILTON KEYNES APRIL 2025/image.jpg`
  
- **For Batch**: Enter the folder path
  - Example: `./MILTON KEYNES APRIL 2025`
  - Example: `~/photos`

### Step 3: Select Output Directory
Choose where to save converted images:
- Leave empty to create auto folder (recommended)
- Or enter custom path

### Step 4: Set Quality (1-100)
```
Quality 80  (default) → Web standard, 30-40% smaller
Quality 90+ → High quality, 15-25% smaller  
Quality 60-70 → Thumbnails, 60-70% smaller
```

### Step 5: Set Maximum Width (Optional)
Enter width in pixels (e.g., `1000`) or leave empty for no resize.

### Step 6: Confirm & Convert
Review settings and press `yes` to convert!

---

## 📝 Examples

### Example 1: Single High-Quality Image
```
Select option: 1 (Single Image)
Enter image path: ~/Downloads/my-photo.jpg
Output directory: (press Enter to auto)
Quality: 90
Max Width: 1000
Confirm: yes
```
**Result:** Creates WebP with excellent quality, max 1000px wide

### Example 2: Batch Convert Folder
```
Select option: 2 (Batch)
Enter directory: ./MILTON KEYNES APRIL 2025
Output directory: (press Enter to auto)
Quality: 85
Max Width: (press Enter for no resize)
Confirm: yes
```
**Result:** All images → WebP in new folder, 85% quality

### Example 3: Thumbnail Conversion
```
Select option: 2 (Batch)
Enter directory: ./portfolio-images
Output directory: ./thumbs
Quality: 60
Max Width: 500
Confirm: yes
```
**Result:** Small thumbnails (60% quality, max 500px)

---

## 💡 Tips & Best Practices

| Scenario | Quality | Max Width | Result |
|----------|---------|-----------|--------|
| **Website Blog** | 80 | 1200 | Fast loading, great quality |
| **E-commerce** | 85 | 1000 | Product images, balanced |
| **Thumbnails** | 60 | 500 | Social media, avatars |
| **Portfolio** | 92 | 1600 | Professional, high quality |
| **Gallery** | 80 | 2000 | Full resolution, optimized |

### Recommended Settings by Use

- **Default (80 quality, no resize)**: Balanced approach
- **With max width (1000px)**: Save 70-80% space ⭐
- **Low quality (60)**: When file size is critical
- **High quality (90+)**: Professional/premium content

---

## ⌨️ Keyboard Shortcuts

- **Ctrl+C**: Cancel at any time
- **Enter**: Use default value
- Press **yes** or **y** to confirm

---

## 📂 Output Structure

```
Original Folder:
  └─ MILTON KEYNES APRIL 2025/
     ├─ image1.jpg
     ├─ image2.jpg
     └─ image3.jpg

Output Created:
  └─ MILTON KEYNES APRIL 2025 - WebP/
     ├─ image1.webp  (70-80% smaller)
     ├─ image2.webp
     └─ image3.webp
```

---

## 🛠️ Alternative: Command Line Version

If you prefer command-line (advanced users):
```bash
source venv/bin/activate
python convert_images.py --batch ./folder --max-width 1000 -q 85 -v
python convert_images.py image.jpg -w 1000 --verbose
python convert_images.py --help
```

---

## ✨ Features

✅ **User-Friendly**: No command-line knowledge needed  
✅ **Guided Steps**: Clear prompts at every stage  
✅ **Safe Defaults**: Recommended values pre-filled  
✅ **Path Validation**: Checks paths before processing  
✅ **Real-time Stats**: Shows file size savings  
✅ **Batch Processing**: Convert 50+ images at once  
✅ **Flexible Output**: Auto-create or custom folders  
✅ **Quality Control**: Full range of options  
✅ **Aspect Ratio**: Resizing maintains proportions  

---

## 🐛 Troubleshooting

**Q: "Path not found" error**
- A: Use full path (~/ or ./) or check spelling
- Example: `~/MILTON KEYNES APRIL 2025` (tilde = home folder)

**Q: Images look blurry**
- A: Use higher quality: 85-90 instead of 80

**Q: File size not small enough**
- A: Use lower quality (60-70) or smaller max width

**Q: Can't find output images**
- A: Check "MILTON KEYNES APRIL 2025 - WebP" folder

---

## 📞 Quick Reference

```bash
# Start interactive mode (easiest!)
bash run.sh

# Or directly
source venv/bin/activate
python interactive_converter.py

# When done
deactivate
```

---

**Happy Converting! 🎉**
