# import dependency libraries
import base64
import cv2
import numpy as np

# convert Base64 to image
def base64_to_image(base64_str: str):
    image_bytes = base64.b64decode(base64_str)
    np_arr = np.frombuffer(image_bytes, np.uint8)
    image = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

    if image is None:
        raise ValueError("Invalid image data")

    return image

# convert image to Base64
def image_to_base64(image) -> str:
    success, buffer = cv2.imencode(".jpg", image)
    if not success:
        raise ValueError("Failed to encode image")

    return base64.b64encode(buffer.tobytes()).decode("utf-8")