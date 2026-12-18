# CUDA и Docker
```bash
docker build -t cuda-demo .
docker run --rm cuda-demo

docker system df
docker run --rm cuda-demo env | grep -E 'NVIDIA|CUDA'

docker run --rm cuda-demo env | Select-String -Pattern 'NVIDIA|CUDA'

docker run --rm --gpus all cuda-demo

uv init --bare --python 3.12
uv add scikit-learn joblib

uv add --group serve fastapi "uvicorn[standard]"

MODEL_DIR=./local-models uv run train.py

$env:MODEL_DIR = "./local-models"
uv run train.py

rm -rf local-models

rm -Recurse -Force local-models

docker build -f Dockerfile.train -t iris-train .

docker image ls

mkdir -p models

docker run --rm -v "$(pwd)/models:/models" iris-train

docker build -f Dockerfile.serve -t iris-serve .

docker run -d --name  iris-api -p 8000:8000 -v "$(pwd)/models:/models:ro" iris-serve

docker rm -f iris-api

curl -s localhost:8000/health

curl.exe -s http://localhost:8000/health

curl -s -X POST localhost:8000/predict -H "Content-Type: application/json" -d '{"features": [5.1, 3.5, 1.4, 0.2]}'

curl -s -X POST localhost:8000/predict -H "Content-Type: application/json" -d '{"features": [6.7, 3.0, 5.2, 2.3]}'

docker logs iris-api
```