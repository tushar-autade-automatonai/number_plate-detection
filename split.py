"/home/tusharautade/Downloads/number_plate detection/num_plate/images"import os
import random
import shutil
 
# --------- USER SETTINGS ---------
ROOT_DIR = "/home/tusharautade/Downloads/number_plate detection/num_plate/images"
IMAGE_EXTS = [".jpg", ".jpeg", ".png"]
VAL_RATIO = 0.25  # 25% for validation
# ----------------------------------
 
 
def is_image_file(filename):
    return any(filename.lower().endswith(ext) for ext in IMAGE_EXTS)
 
 
def main():
    images_dir = os.path.join(ROOT_DIR, "images")
    labels_dir = os.path.join(ROOT_DIR, "labels")
 
    images_train = os.path.join(images_dir, "train")
    images_val = os.path.join(images_dir, "val")
    labels_train = os.path.join(labels_dir, "train")
    labels_val = os.path.join(labels_dir, "val")
 
    # Create folders if not exist
    os.makedirs(images_train, exist_ok=True)
    os.makedirs(images_val, exist_ok=True)
    os.makedirs(labels_train, exist_ok=True)
    os.makedirs(labels_val, exist_ok=True)
 
    all_files = os.listdir(images_dir)
    image_files = [
        f for f in all_files
        if is_image_file(f) and os.path.isfile(os.path.join(images_dir, f))
    ]
 
    if not image_files:
        print("❌ No images found directly in:", images_dir)
        print("Make sure your images are inside", images_dir, "and not already in train/val.")
        return
 
    print(f"Found {len(image_files)} images. Splitting into train/val...")
 
    random.shuffle(image_files)
    val_count = int(len(image_files) * VAL_RATIO)
    val_files = set(image_files[:val_count])
    train_files = image_files[val_count:]
 
    print(f"Training images: {len(train_files)}")
    print(f"Validation images: {len(val_files)}")
 
    # Move files
    for img_name in image_files:
        src_img = os.path.join(images_dir, img_name)
        label_name = os.path.splitext(img_name)[0] + ".txt"
        src_label = os.path.join(labels_dir, label_name)
 
        if img_name in val_files:
            dst_img = os.path.join(images_val, img_name)
            dst_label = os.path.join(labels_val, label_name)
        else:
            dst_img = os.path.join(images_train, img_name)
            dst_label = os.path.join(labels_train, label_name)
 
        # Move image
        shutil.move(src_img, dst_img)
 
        
        if os.path.exists(src_label):
            shutil.move(src_label, dst_label)
        else:
            print(f"⚠️ Warning: label not found for image {img_name} ({src_label})")
 
    print("✅ Done! Train/val split complete.")
    print("Images/train:", images_train)
    print("Images/val  :", images_val)
    print("Labels/train:", labels_train)
    print("Labels/val  :", labels_val)
 
 
if __name__ == "__main__":
    main()
