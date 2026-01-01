# manual_splits.py
import pathlib, shutil, csv

ROOT = pathlib.Path("training")      # folder with all .fasta files
OUT  = pathlib.Path("data_splits")   # where we create train/val + labels

TRAIN_DIR = OUT / "train"
VAL_DIR   = OUT / "val"

# clean + recreate output dirs
for p in [TRAIN_DIR, VAL_DIR]:
    if p.exists():
        shutil.rmtree(p)
    p.mkdir(parents=True, exist_ok=True)

# get all fasta files in training/
all_files = sorted(ROOT.glob("*.fna"))   # matches .fasta, .fa, etc.
print("Total FASTA files found:", len(all_files))

# simple split: first 80% train, last 20% val (you can change this)

train_files = all_files[:100]

val_files   = all_files[:100]

def copy_and_label(files, dest_dir, csv_path):
    rows = []
    for fp in files:
        cls = fp.stem          # class name = file name without extension (e.g. "site_601")
        dst = dest_dir / fp.name
        shutil.copy2(fp, dst)
        rows.append((fp.name, cls))
    with open(csv_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["filename", "class"])
        w.writerows(rows)
    print(csv_path, "->", len(rows), "rows")

copy_and_label(train_files, TRAIN_DIR, OUT/"labels_train.csv")
copy_and_label(val_files,   VAL_DIR,   OUT/"labels_val.csv")

print("Done. Structure is now:")
print("  data_splits/train ->", len(train_files), "files")
print("  data_splits/val   ->", len(val_files), "files")
