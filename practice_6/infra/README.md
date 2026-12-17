# MLOps Practice 6 - DVC Pipeline + MLflow + Podman (S3)

Воспроизводимый ML-пайплайн: подготовка данных -> обучение -> оценка, с версионированием DVC, логированием в MLflow и удалённым S3-хранилищем (MinIO/RustFS) в Podman.

## Стек
- **uv** - управление Python-окружением
- **DVC** - версионирование данных и пайплайна
- **MLflow** - трекинг экспериментов
- **Podman / podman-compose** - S3-совместимое хранилище (MinIO/RustFS)

## Запуск инфраструктуры (Podman)
```bash
podman machine start
podman-compose up -d --build
podman ps
podman ps -a
```

S3-хранилище доступно на http://localhost:9000.

## Инициализация репозитория и окружения
```bash
git init -b main
uv sync
```

## Генерация данных и добавление в DVC
```bash
uv run python .\src\make_data.py
uv run dvc add .\data\raw.csv
```

## Создание стадий пайплайна
```bash
dvc stage add -n prepare -d src/prepare.py -d data/raw.csv -o data/prepared python src/prepare.py
dvc stage add -n train -d src/train.py -d src/model.py -d data/prepared/train.csv -o models python src/train.py
dvc stage add -n evaluate -d src/evaluate.py -d src/model.py -d models -d data/prepared/test.csv -m metrics.json python src/evaluate.py
```

## Запуск MLflow UI
```bash
Start-Process -FilePath "uv" -ArgumentList "run","mlflow","ui","--port","5000" -WindowStyle Hidden -RedirectStandardOutput "mlflow.log" -RedirectStandardError "mlflow.err"
```

UI доступен на http://localhost:5000.

## Настройка DVC remote (S3)
```bash
uv run dvc remote add -d storage s3://dvc/store
uv run dvc remote modify storage endpointurl http://localhost:9000
uv run dvc remote modify --local storage access_key_id rustfsadmin
uv run dvc remote modify --local storage secret_access_key rustfsadmin
```

## Воспроизведение пайплайна
```bash
uv run dvc repro
```

## Проверка результатов
```bash
cat .\metrics.json
uv run dvc dag
uv run dvc status
```

## Сетка экспериментов через DVC queue
```bash
$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"
uv run dvc exp run --queue -S 'train.lr=0.001,0.1' -S 'train.hidden=4,32'
```

Просмотр и запуск очереди:
```bash
uv run dvc exp show
uv run dvc exp run --run-all
```

Управление очередью:
```bash
uv run dvc queue remove --queued
uv run dvc queue kill
uv run dvc queue start
uv run dvc queue status
```

Просмотр результатов и применение лучшего эксперимента:
```bash
uv run dvc exp show
uv run dvc exp apply elder-weir
```