### Установка и запуск
# Инициализация проекта
```bash
uv init
```
# Добавление зависимостей
```bash
uv add torch mlflow scikit-learn matplotlib lightning
```
# Обучение без MLflow
```bash
uv run .\train_manual.py
```
# Обучение с ручным логированием
```bash
uv run .\train_mlflow.py
```
# Обучение с артефактами (графики + модель)
```bash
uv run python .\train_artifacts.py
```
# Обучение с Lightning + autolog
```bash
uv run python .\train_autolog.py
```
# Поиск лучших запусков
```bash
uv run .\search_runs.py
```
### Запуск сервера
```bash
uv run mlflow ui --port 5000
```

# Запуск с явными параметрами
```bash
uv run mlflow server
--backend-store-uri sqlite:///mlflow.db
--artifacts-destination ./mlartifacts
--host 0.0.0.0 --port 5000
```

* --backend-store-uri - Где хранить метаданные (SQLite)
* --artifacts-destination - Где хранить артефакты
* --host 0.0.0.0 - Доступ извне (не только localhost)

# nohup uv run mlflow ui --port 5000 > mlflow.log 2>&1 &

nohup в Windows не работает - это команда Unix. Символ & в PowerShell не является фоновым оператором.

Рекомендуемый способ - запустить в отдельном окне и не закрывать:
```bash
uv run mlflow ui --port 5000
```

Если нужен фоновый процесс:
```bash
Start-Process -FilePath "uv" -ArgumentList "run","mlflow","ui","--port","5000" -WindowStyle Hidden -RedirectStandardOutput "mlflow.log" -RedirectStandardError "mlflow.err"
```


Важно: Start-Process создаёт обычный процесс, а не PowerShell Job - поэтому Get-Job его не видит.

### Работа с mlflow.db (SQLite)
mlflow.db - это база данных SQLite. 
Команда file в Windows отсутствует (file .\mlflow.db)

### Просмотр таблиц и данных
# Список таблиц (SQL, а не dot-команда .tables)
```bash
uv run python -m sqlite3 mlflow.db "SELECT name FROM sqlite_master WHERE type='table';"
```

# Эксперименты
```bash
uv run python -m sqlite3 mlflow.db "SELECT experiment_id, name FROM experiments;"
```

# Запуски
```bash
uv run python -m sqlite3 mlflow.db "SELECT name, status FROM runs;"
```

# Параметры (первые 10)
```bash
uv run python -m sqlite3 mlflow.db "SELECT key, value FROM params limit 10;"
```


### Особенности Windows
# Кодировка консоли и эмодзи MLflow
Консоль Windows использует cp1251, которая его не поддерживает -> UnicodeEncodeError
# В начало скрипта вставляем
```bash
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.stderr.reconfigure(encoding='utf-8', errors='replace')
```

### Фоновый запуск: nohup / & / jobs
nohup cmd & - Нет аналога в Windows. Есть Start-Process

jobs - нет такой команды. Есть Get-Job

Start-Job - есть такая команда, но задание умирает при закрытии окна

Start-Process - независимый процесс, но не виден в Get-Job

Start-Process и Start-Job - разные вещи. Get-Job показывает только задания, созданные через Start-Job в текущем сеансе.

### Проверка доступности сервера
```bash
Invoke-WebRequest http://localhost:5000 -UseBasicParsing
```


### Диагностика
# Показывает PID процесса, который слушает порт 5000 в состоянии LISTEN.
```bash
Get-NetTCPConnection -LocalPort 5000 -State Listen | Select-Object OwningProcess
```
# По найденному PID показывает имя процесса, путь, память и т.д.
```bash
Get-Process -Id <PID>
```
# Показывает все процессы uv и python в системе.
```bash
Get-Process | Where-Object { $_.ProcessName -match "uv|python" }
```

### Остановка: попытка убить процесс
# Сохраняет PID в переменную $pid.
```bash
$pid = (Get-NetTCPConnection -LocalPort 5000 -State Listen).OwningProcess
```

# Попытка завершить процесс с указанным PID.
```bash
Stop-Process -Id $pid
```

# Gоказывает не только PID, но и адрес (127.0.0.1 / 0.0.0.0 / ::1) и порт.
```bash
Get-NetTCPConnection -LocalPort 5000 -State Listen | Select-Object LocalAddress, LocalPort, OwningProcess
```