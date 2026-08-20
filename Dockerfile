# build dependency
FROM python:3.11-slim AS builder

WORKDIR /build

# create virtual environment
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# copy requirements.txt first to use docker layer cache
COPY requirements.txt .

# install python dependencies into venv
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# runtime image
FROM python:3.11-slim AS runtime

# create non-root user for security
RUN addgroup --system appgroup && adduser --system --ingroup appgroup appuser

WORKDIR /app

# install only required runtime system libraries
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# copy virtual environment from builder and set ownership directly
COPY --from=builder --chown=appuser:appgroup /opt/venv /opt/venv

ENV PATH="/opt/venv/bin:$PATH"
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV YOLO_CONFIG_DIR=/tmp/Ultralytics

# copy application code and model
COPY --chown=appuser:appgroup app ./app
COPY --chown=appuser:appgroup model ./model

# switch to non-root user
USER appuser

EXPOSE 8000

# production command
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]