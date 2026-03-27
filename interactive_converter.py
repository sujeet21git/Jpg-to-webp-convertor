#!/usr/bin/env python3
"""
User-Friendly Image to WebP Converter
Interactive script that guides users through image conversion
"""

import os
import sys
from pathlib import Path
from PIL import Image
from typing import Optional, Tuple
from tqdm import tqdm


def clear_screen():
    """Clear terminal screen"""
    os.system('clear' if os.name == 'posix' else 'cls')


def print_header():
    """Print application header"""
    print("\n" + "=" * 60)
    print("🎨 IMAGE TO WEBP CONVERTER 🎨".center(60))
    print("=" * 60 + "\n")


def get_valid_path(prompt: str, is_file: bool = False) -> Path:
    """Get and validate a file or directory path from user"""
    while True:
        user_input = input(prompt).strip()
        
        if not user_input:
            print("❌ Path cannot be empty. Please try again.\n")
            continue
        
        # Expand user home directory
        path = Path(user_input).expanduser()
        
        if is_file:
            if path.exists() and path.is_file():
                return path
            elif path.exists():
                print(f"❌ '{user_input}' is a directory, not a file. Please try again.\n")
            else:
                print(f"❌ File not found: {user_input}. Please try again.\n")
        else:
            if path.exists() and path.is_dir():
                return path
            elif path.exists():
                print(f"❌ '{user_input}' is a file, not a directory. Please try again.\n")
            else:
                print(f"❌ Directory not found: {user_input}. Please try again.\n")


def get_output_path(prompt: str) -> Path:
    """Get output path, creating if necessary"""
    while True:
        user_input = input(prompt).strip()
        
        if not user_input:
            print("❌ Path cannot be empty. Please try again.\n")
            continue
        
        path = Path(user_input).expanduser()
        
        try:
            path.mkdir(parents=True, exist_ok=True)
            return path
        except Exception as e:
            print(f"❌ Cannot create directory: {str(e)}\n")


def get_quality() -> int:
    """Get quality setting from user"""
    while True:
        try:
            quality = input("\n📊 Enter WebP quality (1-100, recommended 80): ").strip()
            
            if not quality:
                return 80  # Default
            
            q = int(quality)
            if 1 <= q <= 100:
                return q
            else:
                print("❌ Quality must be between 1 and 100. Please try again.")
        except ValueError:
            print("❌ Please enter a valid number.")


def get_max_width() -> Optional[int]:
    """Get maximum width setting from user"""
    while True:
        width = input("\n📏 Enter max width in pixels (leave empty for no resize): ").strip()
        
        if not width:
            return None
        
        try:
            w = int(width)
            if w > 0:
                return w
            else:
                print("❌ Width must be greater than 0. Please try again.")
        except ValueError:
            print("❌ Please enter a valid number.")


def convert_single_image(
    input_path: Path,
    output_dir: Path,
    quality: int,
    max_width: Optional[int],
    verbose: bool = True
) -> Tuple[bool, str]:
    """Convert a single image to WebP. Returns (success, message)"""
    try:
        if input_path.suffix.lower() not in ['.jpg', '.jpeg', '.png']:
            return False, f"Unsupported format: {input_path.suffix}"
        
        output_file = output_dir / input_path.with_suffix('.webp').name
        
        # Open image
        try:
            image = Image.open(input_path)
            original_size = image.size
        except Exception as e:
            return False, f"Cannot open image: {str(e)}"
        
        # Resize if needed
        try:
            if max_width and image.width > max_width:
                aspect_ratio = image.height / image.width
                new_height = int(max_width * aspect_ratio)
                image = image.resize((max_width, new_height), Image.Resampling.LANCZOS)
        except Exception as e:
            return False, f"Resize failed: {str(e)}"
        
        # Convert RGBA to RGB
        try:
            if image.mode in ('RGBA', 'LA', 'P'):
                background = Image.new('RGB', image.size, (255, 255, 255))
                background.paste(image, mask=image.split()[-1] if image.mode == 'RGBA' else None)
                image = background
        except Exception as e:
            return False, f"Color conversion failed: {str(e)}"
        
        # Save as WebP
        try:
            image.save(output_file, 'WEBP', quality=quality, method=6)
        except Exception as e:
            return False, f"Save failed: {str(e)}"
        
        # Calculate stats
        try:
            input_size = input_path.stat().st_size / 1024
            output_size = output_file.stat().st_size / 1024
            reduction = ((input_size - output_size) / input_size) * 100
        except Exception as e:
            return False, f"Cannot calculate file size: {str(e)}"
        
        if verbose:
            msg = f"\n✅ Converted: {input_path.name}\n   Original: {input_size:.2f} KB | {original_size[0]}x{original_size[1]}px\n   WebP:     {output_size:.2f} KB | {image.size[0]}x{image.size[1]}px\n   Saved:    {reduction:.1f}%\n   Output:   {output_file}\n"
            return True, msg
        else:
            return True, f"{input_path.name} → {reduction:.1f}% smaller"
    
    except Exception as e:
        return False, f"Unexpected error: {str(e)}"


def batch_convert(
    input_dir: Path,
    output_dir: Path,
    quality: int,
    max_width: Optional[int],
    verbose: bool = True
) -> Tuple[int, int]:
    """Batch convert all images in directory with progress bar"""
    image_files = []
    for ext in ['*.jpg', '*.jpeg', '*.png', '*.JPG', '*.JPEG', '*.PNG']:
        image_files.extend(input_dir.glob(ext))
    
    if not image_files:
        print(f"\n❌ No image files found in '{input_dir.name}'")
        return 0, 0
    
    # Sort for consistent processing
    image_files = sorted(image_files)
    
    print(f"\n🔄 Converting {len(image_files)} image(s) with progress tracking...\n")
    
    successful = 0
    failed = 0
    errors = []
    
    # Use tqdm for progress bar
    with tqdm(total=len(image_files), desc="Converting", unit="img", ncols=80) as pbar:
        for image_file in image_files:
            success, message = convert_single_image(image_file, output_dir, quality, max_width, verbose=False)
            
            if success:
                successful += 1
                pbar.write(f"✅ {image_file.name} → {image_file.with_suffix('.webp').name}")
            else:
                failed += 1
                pbar.write(f"❌ {image_file.name}: {message}")
                errors.append((image_file.name, message))
            
            pbar.update(1)
    
    return successful, failed


def get_conversion_type() -> str:
    """Ask user if they want single or batch conversion or exit"""
    while True:
        print("\n" + "=" * 60)
        print("CONVERSION TYPE")
        print("=" * 60)
        print("1️⃣  Single Image Conversion")
        print("2️⃣  Batch Directory Conversion")
        print("3️⃣  Exit")
        choice = input("\nSelect option (1, 2, or 3): ").strip()
        
        if choice in ['1', '2', '3']:
            if choice == '3':
                return 'exit'
            return 'single' if choice == '1' else 'batch'
        print("❌ Invalid choice. Please select 1, 2, or 3.")


def show_recommendations():
    """Show quality recommendations"""
    print("\n" + "=" * 60)
    print("💡 QUALITY RECOMMENDATIONS")
    print("=" * 60)
    print("📊 Quality 80  (default) → Best for web (30-40% smaller)")
    print("📊 Quality 90+          → High quality (15-25% smaller)")
    print("📊 Quality 60-70        → Thumbnails (60-70% smaller)")
    print("=" * 60)


def main():
    """Main interactive menu"""
    try:
        while True:
            clear_screen()
            print_header()
            
            # Get conversion type
            conv_type = get_conversion_type()
            
            # Handle exit option
            if conv_type == 'exit':
                clear_screen()
                print_header()
                print("👋 Thank you for using Image to WebP Converter!")
                print("=" * 60 + "\n")
                break
            
            clear_screen()
            print_header()
            
            # Get input path
            if conv_type == 'single':
                print("\n📁 SELECT INPUT IMAGE FILE")
                print("-" * 60)
                print("Examples: ~/photos/image.jpg, ./images/pic.png")
                input_path = get_valid_path("Enter image file path: ", is_file=True)
            else:
                print("\n📁 SELECT INPUT DIRECTORY")
                print("-" * 60)
                print("Examples: ~/photos, ./images, ./MILTON KEYNES APRIL 2025")
                input_path = get_valid_path("Enter directory path: ", is_file=False)
            
            clear_screen()
            print_header()
            
            # Get output directory
            print("\n📁 SELECT OUTPUT DIRECTORY")
            print("-" * 60)
            print("Leave empty to create in same location")
            output_default = input_path.parent if conv_type == 'single' else input_path.parent
            user_output = input(f"Enter output directory (default: {output_default}): ").strip()
            
            if user_output:
                output_dir = get_output_path("")
            else:
                if conv_type == 'single':
                    output_dir = input_path.parent
                else:
                    output_dir = Path(input(f"Create new folder name [default: {input_path.name} - WebP]: ").strip() or f"{input_path.name} - WebP")
                    output_dir = input_path.parent / output_dir
                    output_dir.mkdir(parents=True, exist_ok=True)
            
            clear_screen()
            print_header()
            
            # Show quality recommendations
            show_recommendations()
            
            # Get quality
            quality = get_quality()
            
            # Get max width
            max_width = get_max_width()
            
            # Confirm and convert
            clear_screen()
            print_header()
            
            print("\n" + "=" * 60)
            print("📋 CONVERSION SETTINGS")
            print("=" * 60)
            print(f"📂 Input:      {input_path}")
            print(f"📂 Output:     {output_dir}")
            print(f"📊 Quality:    {quality}")
            print(f"📏 Max Width:  {max_width if max_width else 'No resize'}")
            print("=" * 60)
            
            confirm = input("\n✅ Start conversion? (yes/no): ").strip().lower()
            
            if confirm not in ['yes', 'y']:
                print("\n❌ Conversion cancelled.")
                continue
            
            clear_screen()
            print_header()
            
            # Perform conversion
            if conv_type == 'single':
                success, message = convert_single_image(input_path, output_dir, quality, max_width)
                if success:
                    print(message)
                    print("✅ Conversion completed successfully!")
                else:
                    print(f"❌ Conversion failed: {message}")
            else:
                successful, failed = batch_convert(input_path, output_dir, quality, max_width)
                print(f"\n" + "=" * 60)
                print(f"✅ Successfully converted: {successful} images")
                if failed > 0:
                    print(f"❌ Failed: {failed} images")
                print("=" * 60)
            
            # Ask if user wants to convert more
            again = input("\n🔄 Convert more images? (yes/no): ").strip().lower()
            if again not in ['yes', 'y']:
                clear_screen()
                print_header()
                print("👋 Thank you for using Image to WebP Converter!")
                print("=" * 60 + "\n")
                break
    
    except KeyboardInterrupt:
        print("\n\n⛔ Cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()
