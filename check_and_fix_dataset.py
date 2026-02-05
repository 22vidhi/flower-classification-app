"""
Check all images in `dataset/` subfolders: try to open with PIL, verify, and move corrupted/empty files to a `corrupted/` subfolder.
Usage: run with the project's venv python.
"""
import os
import shutil
from PIL import Image

DATASET_DIR = "dataset"

summary = {}

for root, dirs, files in os.walk(DATASET_DIR):
    
    if os.path.basename(root) == "corrupted":
        continue
   
    rel = os.path.relpath(root, DATASET_DIR)
    if rel == ".":
        continue
    class_name = rel.split(os.sep)[0]
    class_summary = summary.setdefault(class_name, {"checked": 0, "moved": []})

    for fname in files:
        fpath = os.path.join(root, fname)
        class_summary["checked"] += 1
        try:
            if os.path.getsize(fpath) == 0:
                raise IOError("zero-size file")
            with Image.open(fpath) as im:
                im.verify()  
        except Exception as e:

            corrupted_dir = os.path.join(DATASET_DIR, class_name, "corrupted")
            os.makedirs(corrupted_dir, exist_ok=True)
            dest = os.path.join(corrupted_dir, fname)
          
            base, ext = os.path.splitext(fname)
            i = 1
            while os.path.exists(dest):
                dest = os.path.join(corrupted_dir, f"{base}_{i}{ext}")
                i += 1
            shutil.move(fpath, dest)
            class_summary["moved"].append((fname, str(e)))


print("Dataset check complete. Summary:")
for cls, s in summary.items():
    print(f"- {cls}: checked={s['checked']}, moved_corrupted={len(s['moved'])}")
    for fname, reason in s['moved']:
        print(f"   - moved: {fname}  (reason: {reason})")

print('\nFiles moved into `dataset/<class>/corrupted/` for manual inspection.')
