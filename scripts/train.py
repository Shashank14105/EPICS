from pathlib import Path
import argparse
from ultralytics import YOLO

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data", required=True)
    p.add_argument("--epochs", type=int, default=50)
    p.add_argument("--imgsz", type=int, default=640)
    p.add_argument("--batch", type=int, default=8)
    p.add_argument("--device", default="0")
    p.add_argument("--workers", type=int, default=2)
    a = p.parse_args()
    if not Path(a.data).is_file():
        raise FileNotFoundError(a.data)
    model = YOLO("yolo11n.pt")
    model.train(data=a.data, epochs=a.epochs, imgsz=a.imgsz,
                batch=a.batch, device=a.device, workers=a.workers,
                project="runs/roadguard", name="yolo11n_rdd_india_baseline",
                patience=15, plots=True, save=True, pretrained=True, seed=42)

if __name__ == "__main__":
    main()
