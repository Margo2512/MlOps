# Docker
## Flask-приложение
```bash
uv init --no-package flask-app
```
Создаёт проект `flask-app` без сборки как пакета (не требует `src/.../__init__.py`).

Запускает Flask-приложение локально:
```bash
uv run .\app.py
```

Проверяет ответ приложения на `http://localhost:8000` (PowerShell-аналог `curl`):
```bash
(Invoke-WebRequest -Uri "http://localhost:8000" -UseBasicParsing).Content
```

Собирает Docker-образ из `Dockerfile` в текущей директории:
```bash
docker build .
```

Создаёт/обновляет `uv.lock` - фиксирует версии зависимостей для воспроизводимости
```bash
uv lock
```

Повторная сборка образа и список локальных образов:
```bash
docker build .
docker image ls
```

Сборка образа с именем `flask-app` и список всех образов (включая промежуточные):
```bash
docker build -t flask-app .
docker image ls -a
```

Запуск контейнера в фоне (`-d`) и список запущенных контейнеров:
```bash
docker run -d flask-app:latest
docker ps
```

Вход внутрь контейнера (`bash`), установка `curl` и проверка приложения изнутри:
```bash
docker exec -it <NAMES> bash
apt install curl
curl localhost:8000
```

Принудительное удаление контейнера:
```bash
docker rm -f <CONTAINER ID>
```

Запуск контейнера с пробросом порта `8000` хоста на `8000` контейнера:
```bash
docker run -d -p 8000:8000 flask-app:latest
```

Остановка контейнера:
```bash
docker stop <CONTAINER ID>
```

Загрузка образа nginx и запуск контейнера:
```bash
docker pull nginx:latest
docker run nginx:latest
```

Список всех контейнеров (запущенных и остановленных):
```bash
docker ps -a
```

Запуск остановленного контейнера, перезапуск, просмотр логов, слежение за логами в реальном времени (`-f`), последние 100 строк (`--tail 100`):
```bash
docker start <CONTAINER ID>
docker restart <CONTAINER ID>
docker logs <CONTAINER ID>
docker logs -f <CONTAINER ID>
docker logs --tail 100 <CONTAINER ID>
```