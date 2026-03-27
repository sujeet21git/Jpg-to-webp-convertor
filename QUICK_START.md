# Quick Reference Guide

## 📋 Common Commands

```bash
# Activate environment (do this first)
source venv/bin/activate

# Deactivate environment (when done)
deactivate

# Single file conversion
python convert_images.py photo.jpg
python convert_images.py photo.jpg -v  # with details

# High quality (slower, larger)
python convert_images.py photo.jpg -q 95

# Low quality (faster, smaller - good for thumbnails)
python convert_images.py photo.jpg -q 60

# Custom output path
python convert_images.py photo.jpg -o web/photo.webp

# Batch convert entire directory
python convert_images.py --batch ./photos/
python convert_images.py -b ./photos/ -v  # verbose

# Batch with custom quality and output dir
python convert_images.py -b ./photos/ -q 85 -o ./webp-output/
```

## 🎯 Recommended Settings by Use Case

**Blog/Article Images (Default)**
```bash
python convert_images.py image.jpg
# Quality: 80 (default)
# Result: ~30-40% smaller, visually identical
```

**High-Quality Portfolio/Professional**
```bash
python convert_images.py image.jpg -q 90
# Quality: 90
# Result: ~15-25% smaller, barely noticeable difference
```

**Thumbnails/Avatars**
```bash
python convert_images.py image.jpg -q 60
# Quality: 60
# Result: ~60-70% smaller, acceptable for small images
```

**E-commerce Product Images**
```bash
python convert_images.py image.jpg -q 85
# Quality: 85
# Result: ~20-35% smaller, maintains quality
```

## 📊 File Size Reduction Examples

| Format | Original | Quality | WebP | Saved |
|--------|----------|---------|------|-------|
| PNG | 1.5 MB | 80 | 420 KB | 72% |
| JPG | 2.3 MB | 80 | 1.2 MB | 48% |
| PNG | 890 KB | 90 | 510 KB | 43% |
| JPG | 1.6 MB | 60 | 620 KB | 61% |

## 🚀 Workflow Example

```bash
# 1. Activate environment
source venv/bin/activate

# 2. Create image folders
mkdir -p ./website-images/original ./website-images/webp

# 3. Copy your JPG/PNG images to original folder
cp ~/Downloads/*.jpg ./website-images/original/

# 4. Batch convert all
python convert_images.py -b ./website-images/original/ \
    -o ./website-images/webp/ -q 85 -v

# 5. Check results
ls -lh ./website-images/webp/

# 6. Deactivate
deactivate
```

## 💡 Tips

- **Quality 80**: Default, best for web. Most people won't notice the difference
- **Quality 90+**: Use for professional/portfolio sites
- **Quality 50-70**: Use for thumbnails, avatar images
- **Batch processing**: Great for converting entire photo galleries
- **-v flag**: Shows detailed statistics, useful when optimizing

## 🐛 Troubleshooting

**"command not found: python"**
- Activate environment first: `source venv/bin/activate`

**"No such file or directory"**
- Check image path is correct
- Use full path or relative path from project directory

**"Unsupported file format"**
- Only JPG, JPEG, PNG are supported
- Check file extension is correct

## 📚 Full Help
```bash
python convert_images.py --help
```
