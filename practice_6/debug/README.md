## Отладка и профилирование
### PDB — интерактивный отладчик

Запуск с остановкой на `breakpoint()` / `pdb.set_trace()`:
```bash
uv run python debug/01_pdb.py
```

Внутри отладчика введите:
l - показать текущий контекст (list), q - выйти (quit).


### Отключение breakpoint() через переменную окружения
Linux/macOS:
```bash
PYTHONBREAKPOINT=0 uv run python debug/01_pdb.py
```

PowerShell:
```bash
$env:PYTHONBREAKPOINT = "0"
uv run python debug/01_pdb.py
```

### Профилирование
```bash
uv run python .\debug\02_profiler_basics.py
uv run python .\debug\03_profile_loop.py
uv run python .\debug\04_memory.py
uv run python .\debug\05_gradients.py sigmoid
```

### Анализ trace-файла
Linux/macOS:
```bash
grep -m1 -B2 -A4 '"name": "load_batch"' loop.trace.json
```