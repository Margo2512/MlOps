# ONNX, градиенты и реестр моделей MLflow

Экспорт моделей в ONNX, диагностика градиентов, запуск MLflow и работа с MLflow Model Registry.

## Установка окружения
```bash
uv sync
```

## Экспорт PyTorch -> ONNX
```bash
uv add torchvision onnxscript
uv run .\onnx\01_pytorch_to_onnx.py
```

## Экспорт TensorFlow / Keras -> SavedModel
```bash
uv add tensorflow keras
uv run .\onnx\02_tf_save_model.py
```

## Конвертация SavedModel -> ONNX
```bash
uv add tf2onnx
uv run python -m tf2onnx.convert --saved-model onnx/models/tf_saved_model --output onnx/models/mobilenet_tf.onnx --opset 17
```

## Визуализация ONNX в Netron
```bash
uv add netron
uv run netron -b onnx/models/mobilenet_tf.onnx
```

Флаг -b открывает модель в браузере

## Диагностика градиентов
```bash
uv run .\onnx\gradients\01_detect_anomaly.py
uv run .\onnx\gradients\01_detect_anomaly.py --anomaly
uv run .\onnx\gradients\01_detect_anomaly.py --fix
```

--anomaly - включает torch.autograd.set_detect_anomaly(True)

--fix - добавляет eps = 1e-8 в sqrt, чтобы избежать NaN при x = 0

## Запуск MLflow
Локально:
```bash
uv run mlflow ui --port 5000
```

В Podman:
Проверка Podman:
```bash
podman ps
podman machine start
```

Запуск контейнера MLflow:
```bash
podman run -d --name mlflow-practice -p 5050:5000 -v mlflow-practice-data:/mlflow -e MLFLOW_SERVER_ENABLE_JOB_EXECUTION=false ghcr.io/mlflow/mlflow:v3.18.0 mlflow server --host 0.0.0.0 --port 5000 --backend-store-uri sqlite:////mlflow/mlflow.db --artifacts-destination /mlflow/artifacts
```

Проверка контейнера:
```bash
podman ps -a
```

Удаление контейнера:
```bash
podman rm -f <CONTAINER ID>
```

## Регистрация модели в MLflow Model Registry
```bash
uv add mlflow
uv run python .\onnx\registry\01_register.py 0.01
uv run python .\onnx\registry\01_register.py 1
```

## Управление стадиями и алиасами
```bash
uv run .\onnx\registry\02_stage.py 1 Staging
uv run .\onnx\registry\02_stage.py 2 Production
uv run .\onnx\registry\03_alias.py champion 1
```

## Загрузка модели из реестра
```bash
uv run .\onnx\registry\04_load.py models:/iris-model@champion
uv run .\onnx\registry\04_load.py models:/iris-model/1
uv run .\onnx\registry\04_load.py models:/iris-model/Staging
```