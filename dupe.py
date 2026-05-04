import os
import shutil
from PIL import Image
import imagehash
from tqdm import tqdm

def organize_duplicates(target_folder):
    """
    Finds visually similar images using pHash and moves duplicates 
    to a dedicated folder to keep the collection clean.
    """
    # 1. Setup destination folder
    output_dir = os.path.join(target_folder, "detected_duplicates")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    image_hashes = {}
    duplicate_count = 0
    valid_formats = ('.png', '.jpg', '.jpeg', '.webp', '.bmp')

    # List all supported image files
    files = [f for f in os.listdir(target_folder) if f.lower().endswith(valid_formats)]
    
    print(f"Target Directory: {target_folder}")
    print(f"Found {len(files)} images. Starting perceptual scan...")

    # 2. Scanning process
    for file_name in tqdm(files, desc="Processing"):
        file_path = os.path.join(target_folder, file_name)
        
        try:
            with Image.open(file_path) as img:
                # pHash is robust against resizing and renaming
                v_hash = str(imagehash.phash(img))

            if v_hash in image_hashes:
                shutil.move(file_path, os.path.join(output_dir, file_name))
                duplicate_count += 1
            else:
                image_hashes[v_hash] = file_name
                
        except Exception as e:
            print(f"\n[Error] Skipping {file_name}: {e}")

    print("\n" + "="*40)
    print("Scan Completed!")
    print(f"Duplicates Moved: {duplicate_count}")
    print(f"Check folder: {output_dir}")
    print("="*40)

# The 'Guard'
if __name__ == "__main__":
    path_target = os.getcwd()

    if os.path.exists(path_target):
        organize_duplicates(path_target)
    else:
        print("Directory not found. Please check the path.")