# import the dependency libraries
# FastAPI for creating the app instance
# HTTPException for throwing a standard HTTP error
from fastapi import FastAPI, HTTPException
# import an asy arch to prevent blocking
from starlette.concurrency import run_in_threadpool
# import StaticFiles for mounting static folder
from fastapi.staticfiles import StaticFiles
# import FileResponse for returning the result
from fastapi.responses import FileResponse

# app.schemas for defining the data structure model and validate the API request and response formats
from app.schemas import PredictRequest, PredictResponse, AnnotateResponse, BoxItem
# app.utils for converting the Base64 to an image and sent it back to Base64
from app.utils import base64_to_image, image_to_base64
# import core AI interence functions
from app.model import run_inference

# instantiating the FastAPI application, title is Fit5225 Yuchen A1
app = FastAPI(title="Fit5225 Yuchen A1")

# mounting the static folder
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# jump to the index.html directly
@app.get("/")
def root():
    return FileResponse('app/static/index.html')

# loading the custom icon
@app.get('/favicon.ico', include_in_schema=False)
async def favicon():
    return FileResponse('app/static/favicon.ico')

# doing the server healthcheck
@app.get("/healthcheck")
def healthcheck():
    return {"status": "ok"}

# defining a POST interface "/api/predict"
@app.post("/api/predict", response_model=PredictResponse)
async def predict(req: PredictRequest):
    try:
        image = await run_in_threadpool(base64_to_image,req.image)
        result = await run_in_threadpool(run_inference, image)

        detections = []
        boxes = []

        if result.boxes is not None and len(result.boxes) > 0:
            for box in result.boxes:
                cls_id = int(box.cls[0].item())
                conf = float(box.conf[0].item())
                x1, y1, x2, y2 = box.xyxy[0].tolist()

                detections.append(result.names[cls_id])
                boxes.append(
                    BoxItem(
                        x=x1,
                        y=y1,
                        width=x2 - x1,
                        height=y2 - y1,
                        probability=conf
                    )
                )

        speed = result.speed or {}

        return PredictResponse(
            uuid=req.uuid,
            count=len(detections),
            detections=detections,
            boxes=boxes,
            speed_preprocess_ms=float(speed.get("preprocess", 0.0)),
            speed_inference_ms=float(speed.get("inference", 0.0)),
            speed_postprocess_ms=float(speed.get("postprocess", 0.0)),
        )

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# image rendering and annotation interface
def infer_and_plot(image_array):
    result = run_inference(image_array)
    annotated = result.plot()
    annotated_b64 = image_to_base64(annotated)
    return annotated_b64

# defining a POST interface "/api/annotate"
@app.post("/api/annotate", response_model=AnnotateResponse)
async def annotate(req: PredictRequest):
    try:
        image = await run_in_threadpool(base64_to_image, req.image)
        annotated_b64 = await run_in_threadpool(infer_and_plot, image)

        return AnnotateResponse(
            uuid=req.uuid,
            annotated_image=annotated_b64
        )

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))