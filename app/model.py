# import dependency libraries
import torch
import numpy as np
from ultralytics import YOLO

# limit PyTorch to only use 1 CPU thread
torch.set_num_threads(1)

# load ONNX model explicitly as detection model
model = YOLO("model/best.onnx", task="detect")

# warm up the model to improve the performance
dummy_img = np.zeros((320, 320, 3), dtype=np.uint8)
model(dummy_img, imgsz=320, conf=0.25, verbose=False)

# defining the external inference interface
def run_inference(image):
    results = model(image, imgsz=320, conf=0.25, verbose=False)
    return results[0]