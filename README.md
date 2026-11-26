# RoadGuard Lite — Backend Starter

Backend-only FastAPI + YOLO11 starter.

## Structure
- `app/`: FastAPI API, inference service, response schemas and prototype visual score.
- `scripts/validate_dataset.py`: validates YOLO image/label pairing and class IDs.
- `scripts/train.py`: trains a YOLO11n baseline.
- `weights/`: put trained `best.pt` here after training.

## Dataset layout
The dataset is external to this backend package:
`RDD_India_4Class/{train,val,test}/{images,labels}` plus `data.yaml`.

## Windows setup
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

## Validate your local dataset
```powershell
python scripts/validate_dataset.py --data "I:\Small Work\RoadGuard_Lite\data\RDD_India_4Class"
```

## Train (run on Colab/GPU with dataset accessible)
```powershell
python scripts/train.py --data "I:\Small Work\RoadGuard_Lite\data\RDD_India_4Class\data.yaml" --epochs 50 --imgsz 640 --batch 8 --device 0
```

Copy the resulting `best.pt` into `weights/best.pt`.

## Start API
```powershell
uvicorn app.main:app --reload
```
Open `http://127.0.0.1:8000/docs`.

## Endpoints
- `GET /`
- `GET /api/v1/health`
- `POST /api/v1/predict` (multipart image upload)

## Notes
No trained weights are included. The API will report the model unavailable until `weights/best.pt` exists. The visual condition score is an experimental heuristic, not a certified pavement condition index. Confirm dataset class mapping and licensing against the exact dataset source before publishing research results.
