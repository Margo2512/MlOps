# Docker и контейнеризация Flask-приложения

## Установка Docker Desktop
```bash
winget install Docker.DockerDesktop
```

## Проверка установки
```bash
docker version
docker run hello-world
```

## Базовые команды Docker
```bash
Запуск контейнера в фоне:
docker run -d alpine
```

Список запущенных контейнеров:
```bash
docker ps
```

Список всех контейнеров (включая остановленные):
```bash
docker ps -a
```

Запуск контейнера с долгоживущим процессом:
```bash
docker run -d alpine sleep 86400
```

Вход внутрь контейнера:
```bash
docker ps
docker exec -it <CONTAINER ID> sh
```
Выход из контейнера: Ctrl+D

Удаление контейнера:
```bash
docker rm -f <CONTAINER ID>
```

## Инициализация Flask-приложения
```bash
uv init --app --vcs none --python 3.12
uv sync
uv add flask
```