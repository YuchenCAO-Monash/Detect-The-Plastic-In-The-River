# import dependency libraries
from pydantic import BaseModel
from typing import List

# define the request body structure
class PredictRequest(BaseModel):
    uuid: str
    image: str

# define the structure of a single bounding box
class BoxItem(BaseModel):
    x: float
    y: float
    width: float
    height: float
    probability: float

# define the return value structure of the prediction interface
class PredictResponse(BaseModel):
    uuid: str
    count: int
    detections: List[str]
    boxes: List[BoxItem]
    speed_preprocess_ms: float
    speed_inference_ms: float
    speed_postprocess_ms: float

# define the return value structure of the annotate interface
class AnnotateResponse(BaseModel):
    uuid: str
    annotated_image: str