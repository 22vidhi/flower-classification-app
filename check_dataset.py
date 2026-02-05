"""
Scan dataset directories, count images per class, and list any files that cannot be opened by PIL.
"""
import os
from PIL import Image

DATA_DIR = 'dataset'

results = {}
errors = []

for class_name in sorted(os.listdir(DATA_DIR)):
    class_path = os.path.join(DATA_DIR, class_name)
    if not os.path.isdir(class_path):
        continue
    files = os.listdir(class_path)
    count = 0
    bad = []
    for fname in files:
        fpath = os.path.join(class_path, fname)
        try:
            with Image.open(fpath) as im:
                im.verify()
            count += 1
        except Exception as e:
            bad.append((fname, str(e)))
    results[class_name] = {'count': count, 'bad': bad}

print('Dataset scan summary:')
for cls, info in results.items():
    print(f"- {cls}: {info['count']} valid images, {len(info['bad'])} bad files")
    if info['bad']:
        print('  Bad files (sample up to 5):')
        for b in info['bad'][:5]:
            print('   -', b[0], '|', b[1])


any_bad = any(len(info['bad'])>0 for info in results.values())
if any_bad:
    print('\nFound corrupted/non-image files. Please review the listed bad files.')
    raise SystemExit(2)
else:
    print('\nAll images appear loadable.')
