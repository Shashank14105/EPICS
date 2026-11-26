from pathlib import Path
from collections import Counter
import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True, help="RDD_India_4Class folder")
    root = Path(parser.parse_args().data)
    totals = Counter()
    errors = []
    image_total = 0
    for split in ("train", "val", "test"):
        image_dir, label_dir = root / split / "images", root / split / "labels"
        if not image_dir.is_dir() or not label_dir.is_dir():
            errors.append(f"{split}: images/labels directory missing")
            continue
        images = [p for p in image_dir.iterdir() if p.suffix.lower() in {".jpg", ".jpeg", ".png"}]
        labels = list(label_dir.glob("*.txt"))
        image_stems = {p.stem for p in images}
        label_stems = {p.stem for p in labels}
        missing, orphan = image_stems - label_stems, label_stems - image_stems
        counts, invalid = Counter(), 0
        for label in labels:
            for line_no, line in enumerate(label.read_text(encoding="utf-8").splitlines(), 1):
                if not line.strip():
                    continue
                try:
                    parts = line.split()
                    if len(parts) != 5:
                        raise ValueError("expected 5 columns")
                    cid = int(parts[0])
                    xywh = [float(x) for x in parts[1:]]
                    if cid not in range(4) or any(x < 0 or x > 1 for x in xywh) or xywh[2] <= 0 or xywh[3] <= 0:
                        raise ValueError("invalid class id or normalized coordinates")
                    counts[cid] += 1
                except Exception as exc:
                    invalid += 1
                    errors.append(f"{label}:{line_no}: {exc}")
        image_total += len(images)
        totals.update(counts)
        print(f"{split}: images={len(images)} labels={len(labels)} missing={len(missing)} orphan={len(orphan)} invalid={invalid} classes={dict(counts)}")
        if missing or orphan or invalid:
            errors.append(f"{split}: dataset integrity check failed")
    print("TOTAL images:", image_total, "TOTAL class instances:", dict(totals))
    if errors:
        print("\n".join(errors))
        raise SystemExit(1)
    print("VALIDATION PASSED")

if __name__ == "__main__":
    main()
