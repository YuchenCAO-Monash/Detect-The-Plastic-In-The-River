import base64
import uuid
from locust import HttpUser, task, constant


IMAGE_PATH = "test.jpg"


def load_image_base64():
    with open(IMAGE_PATH, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


class CloudEcoUser(HttpUser):
    wait_time = constant(0)

    def on_start(self):
        self.image_b64 = load_image_base64()

    def build_payload(self):
        return {
            "uuid": str(uuid.uuid4()),
            "image": self.image_b64
        }

    @task(4)
    def predict(self):
        payload = self.build_payload()

        with self.client.post(
            "/api/predict",
            json=payload,
            name="/api/predict",
            timeout=120,
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure(f"HTTP {response.status_code}: {response.text}")

    @task(1)
    def annotate(self):
        payload = self.build_payload()

        with self.client.post(
            "/api/annotate",
            json=payload,
            name="/api/annotate",
            timeout=120,
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure(f"HTTP {response.status_code}: {response.text}")