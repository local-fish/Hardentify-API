from fastapi import FastAPI, UploadFile, File, Body
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from ultralytics import YOLO
from PIL import Image
import io

app = FastAPI()

model = YOLO("best.pt")
model.eval()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        
    allow_credentials=False,    
    allow_methods=["*"],        
    allow_headers=["*"],        
)

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    image_bytes = await file.read()
    print("Received")

    # Load image
    image = Image.open(io.BytesIO(image_bytes))

    # Run YOLO inference
    results = model(image, conf=0.2)  # Adjust confidence
    
    scan_results = []
    for result in results:
        if result.boxes is None:
            continue

        boxes = result.boxes

        for i in range(len(boxes)):
            x, y, w, h = boxes.xyxy[i].tolist()
            cls_id = int(boxes.cls[i])
            conf = float(boxes.conf[i])

            scan_results.append({
                "x": x,
                "y": y,
                "w": w,
                "h": h,
                "name": model.names[cls_id],
                "color": "#00FF00",   # static or map per class
                "c": conf
            })

    return scan_results
