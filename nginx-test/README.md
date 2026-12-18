# Docker
## Nginx
### Создаёт **именованный том** `nginx-logs` и выводит список томов. Том - это постоянное хранилище Docker, которое живёт отдельно от контейнера: данные в нём сохраняются после остановки и удаления контейнера
```bash
docker volume create nginx-logs
docker volume ls
```

### Запускает контейнер `web`
```bash
docker run -d --name web -p 8080:80 -v ./html:/usr/share/nginx/html:ro -v ./conf/default.conf:/etc/nginx/conf.d/default.conf:ro -v nginx-logs:/var/log/nginx nginx:latest
```
- `-p 8080:80` - проброс порта `8080` хоста на `80` контейнера;
- `-v ./html:/usr/share/nginx/html:ro` - монтирует локальную папку `html` как содержимое сайта (только чтение);
- `-v ./conf/default.conf:/etc/nginx/conf.d/default.conf:ro` - монтирует конфиг nginx (только чтение);
- `-v nginx-logs:/var/log/nginx` - подключает именованный том для логов nginx.

### Проверяет ответ nginx на `http://localhost:8080`
```bash
(Invoke-WebRequest -Uri "http://localhost:8080" -UseBasicParsing).Content
```

### Список всех локальных образов
```bash
docker image ls -a
```

### Удаляет все неиспользуемые образы, контейнеры, сети и тома
```bash
docker system prune -a
```