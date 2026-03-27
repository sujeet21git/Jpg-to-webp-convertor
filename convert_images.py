#!/usr/bin/env python3
"""
Image to WebP Converter
Converts JPG, JPEG, PNG images to WebP format with compression while maintaining quality
"""

import os
import sys
from pathlib import Path
from PIL import Image
import argparse
from typing import Optional


def convert_image_to_webp(
    input_path: str,
    output_path: Optional[str] = None,
    quality: int = 80,
    max_width: Optional[int] = None,
    verbose: bool = False
) -> bool:
    """
    Convert an image to WebP format with compression and optional resizing.
    
    Args:
        input_path: Path to input image (jpg, jpeg, png)
        output_path: Path to output webp file (optional, auto-generated if not provided)
        quality: WebP quality (0-100, default 80 is good for web)
        max_width: Maximum width in pixels (optional, maintains aspect ratio)
        verbose: Print conversion details
    
    Returns:
        True if conversion successful, False otherwise
    """
    try:
        input_file = Path(input_path)
        
        if not input_file.exists():
            print(f"❌ Error: Input file '{input_path}' not found")
            return False
        
        if input_file.suffix.lower() not in ['.jpg', '.jpeg', '.png']:
            print(f"❌ Error: Unsupported file format. Use jpg, jpeg, or png")
            return False
        
        # Generate output path if not provided
        if output_path is None:
            output_path = input_file.with_suffix('.webp')
        
        output_file = Path(output_path)
        
        # Open and convert image
        image = Image.open(input_file)
        original_size = image.size
        
        # Resize image if max_width is specified
        if max_width and image.width > max_width:
            aspect_ratio = image.height / image.width
            new_height = int(max_width * aspect_ratio)
            image = image.resize((max_width, new_height), Image.Resampling.LANCZOS)
        
        # Convert RGBA to RGB if needed (WebP optimization)
        if image.mode in ('RGBA', 'LA', 'P'):
            background = Image.new('RGB', image.size, (255, 255, 255))
            background.paste(image, mask=image.split()[-1] if image.mode == 'RGBA' else None)
            image = background
        
        # Save as WebP with compression
        image.save(output_file, 'WEBP', quality=quality, method=6)
        
        # Calculate file size reduction
        input_size = input_file.stat().st_size / 1024  # KB
        output_size = output_file.stat().st_size / 1024  # KB
        reduction = ((input_size - output_size) / input_size) * 100
        
        if verbose:
            print(f"✅ Converted: {input_file.name}")
            print(f"   Original Size: {input_size:.2f} KB | Dimensions: {original_size[0]}x{original_size[1]}px")
            print(f"   WebP Size:     {output_size:.2f} KB | Dimensions: {image.size[0]}x{image.size[1]}px")
            print(f"   Saved:         {reduction:.1f}%")
            print(f"   Output:        {output_file}\n")
        else:
            print(f"✅ {input_file.name} → {output_file.name} ({reduction:.1f}% smaller)")
        
        return True
    
    except Exception as e:
        print(f"❌ Error converting '{input_path}': {str(e)}")
        return False


def batch_convert(
    input_dir: str,
    output_dir: Optional[str] = None,
    quality: int = 80,
    max_width: Optional[int] = None,
    verbose: bool = False
) -> None:
    """
    Convert all supported images in a directory to WebP.
    
    Args:
        input_dir: Directory containing images
        output_dir: Output directory (default: same as input)
        quality: WebP quality (0-100)
        max_width: Maximum width in pixels (optional)
        verbose: Print conversion details
    """
    input_path = Path(input_dir)
    
    if not input_path.exists():
        print(f"❌ Error: Directory '{input_dir}' not found")
        return
    
    if output_dir is None:
        output_path = input_path
    else:
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
    
    # Find all supported image files
    image_files = []
    for ext in ['*.jpg', '*.jpeg', '*.png', '*.JPG', '*.JPEG', '*.PNG']:
        image_files.extend(input_path.glob(ext))
    
    if not image_files:
        print(f"ℹ️  No image files found in '{input_dir}'")
        return
    
    print(f"🔄 Converting {len(image_files)} image(s)...\n")
    
    successful = 0
    for image_file in image_files:
        output_file = output_path / image_file.with_suffix('.webp').name
        if convert_image_to_webp(str(image_file), str(output_file), quality, max_width, verbose):
            successful += 1
    
    print(f"\n✅ Successfully converted {successful}/{len(image_files)} images")


def main():
    parser = argparse.ArgumentParser(
        description='Convert images (JPG, JPEG, PNG) to WebP format with compression',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  # Convert single image
  python convert_images.py image.jpg
  
  # Convert with custom quality (1-100, default 80)
  python convert_images.py image.png --quality 90
  
  # Resize to max width 1000px and convert
  python convert_images.py image.jpg --max-width 1000
  
  # Convert and save to specific path
  python convert_images.py image.jpg --output compressed/image.webp
  
  # Batch convert directory
  python convert_images.py --batch ./images/
  
  # Batch convert with max width and output directory
  python convert_images.py --batch ./images/ --max-width 1000 --output ./webp-images/
  
  # Verbose output
  python convert_images.py image.jpg --verbose
        '''
    )
    
    parser.add_argument('input', nargs='?', help='Input image file or directory')
    parser.add_argument('-o', '--output', help='Output file or directory path')
    parser.add_argument('-q', '--quality', type=int, default=80, 
                        help='WebP quality (1-100, default 80)')
    parser.add_argument('-w', '--max-width', type=int, default=None,
                        help='Maximum image width in pixels (maintains aspect ratio)')
    parser.add_argument('-b', '--batch', action='store_true',
                        help='Batch convert all images in directory')
    parser.add_argument('-v', '--verbose', action='store_true',
                        help='Verbose output with detailed statistics')
    
    args = parser.parse_args()
    
    if not args.input:
        parser.print_help()
        return
    
    if args.batch:
        batch_convert(args.input, args.output, args.quality, args.max_width, args.verbose)
    else:
        convert_image_to_webp(args.input, args.output, args.quality, args.max_width, args.verbose)


if __name__ == '__main__':
    main()
