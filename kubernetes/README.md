# Kubernetes Practice - kind
## Установка и запуск кластера
```bash
winget install Kubernetes.kind
docker info
kind create cluster --config cluster-config.yaml
```
## Информация о кластере и контексте
```bash
kubectl cluster-info --context kind-kind
kubectl cluster-info
kubectl config current-context
kubectl config view
```
## Namespace и поды
```bash
kubectl get namespaces
kubectl get pods
kubectl get namespace
kubectl get namespaces
kubectl get ns
```
## Поды в namespace stage
```bash
kubectl apply -f pods.yaml -n stage
kubectl get pods
kubectl get pods -n stage
kubectl get pods -n stage -o wide
```
## Логи и отладка
```bash
kubectl logs nginx -n stage
kubectl exec -it nginx -n stage -- bash
kubectl debug nginx -n stage -it --image=busybox
wget localhost:80
```
## Удаление пода
```bash
kubectl delete pod/nginx -n stage
```
## Deployment в namespace stage
```bash
kubectl apply -f deployment.yaml -n stage
kubectl get deployment -n stage
kubectl get pods -n stage
kubectl describe pod <NAME> -n stage
kubectl delete pod <NAME> -n stage
```
## Обновление образа и rollout
```bash
kubectl set image deployment/nginx-deployment -n stage nginx=nginx:1.14.0
kubectl rollout history deploy/nginx-deployment -n stage
kubectl rollout undo deploy/nginx-deployment -n stage --to-revision=1
kubectl get deploy -n stage
kubectl get rs -n stage
```
## Масштабирование
```bash
kubectl scale --replicas 5 deploy/nginx-deployment -n stage
kubectl scale --replicas 1 rs/<NAME> -n stage
```
## Production и просмотр всех подов
```bash
kubectl apply -f deployment.yaml -n production
kubectl get pods -n production
kubectl get pods -o wide -A
```
## Удаление ресурсов
```bash
kubectl delete pods -l app=nginx -n stage
kubectl delete deploy/nginx-deployment -n stage
kubectl delete ns stage
kubectl get ns
```
## ConfigMap, Secrets, Storage и Pod
### ConfigMap
```bash
kubectl create namespace demonstration
kubectl apply -f configmap.yaml -n demonstration
kubectl get cm -n demonstration
kubectl describe cm myconfigmap -n demonstration
kubectl edit cm myconfigmap -n demonstration
kubectl logs env-configmap -n demonstration
```
### Deployment и поды
```bash
kubectl create deployment my-dep --image=busybox -n demonstration
kubectl get deploy -n demonstration
kubectl get pods -n demonstration
kubectl delete pod <NAME> -n demonstration
```
### Вход в под и Secrets
```bash
kubectl exec -it configmap-demo-pod -n demo -- /bin/sh
kubectl apply -f secret.yaml -n demo
kubectl delete -f secret.yaml -n demo
```
### Storage
```bash
kubectl get sc
kubectl get pvc -n demo
kubectl get pvc -A
```
### Pod из манифеста
```bash
kubectl apply -f pod.yml -n demo
kubectl delete -f pod.yml -n demo
```
## Остановка и удаление кластера kind
```bash
kind delete cluster
```
Удаляет локальный кластер Kubernetes, созданный через `kind` (вместе с подами, namespace и другими ресурсами внутри него).

## Установка и настройка Helm
```bash
winget install Helm.Helm
```
Проверка пути и версии Helm:
```bash
& ((Get-ChildItem -Path $env:LOCALAPPDATA\Microsoft\WinGet -Recurse -Filter "helm.exe" -ErrorAction SilentlyContinue | Select-Object -First 1).FullName) version
```
Поиск пути к `helm.exe` и добавление его в `PATH`:
```bash
$helmPath = (Get-ChildItem -Path $env:LOCALAPPDATA\Microsoft\WinGet -Recurse -Filter "helm.exe" -ErrorAction SilentlyContinue | Select-Object -First 1).FullName
Write-Host "Helm path: $helmPath"

$helmDir = Split-Path $helmPath
[Environment]::SetEnvironmentVariable(
    "Path",
    [Environment]::GetEnvironmentVariable("Path", "User") + ";" + $helmDir,
    "User"
)

$env:Path += ";" + (Split-Path $helmPath)
helm version
```
## Работа с Helm

Создание нового чарта:
```bash
helm create test-chart
```
Запуск тестового окружения через Docker Compose:
```bash
docker compose -f docker-compose.test.yaml
```
Установка/обновление релиза с файлом значений:
```bash
helm upgrade --install nginx -f test-values.yaml
```
Генерация манифестов из чарта без установки:
```bash
helm template test-chart --set replicaCount=3
```
Пробный прогон (dry-run) на сервере:
```bash
helm upgrade --install nginx test-chart --dry-run=server
```
Установка релиза в namespace `students`:
```bash
helm upgrade --install nginx test-chart -n students
```
Проверка сервиса на порту `8085`:
```bash
curl localhost:8085
```
Обновление количества реплик:
```bash
helm upgrade --install nginx test-chart -n students --set replicaCount=5
```
Просмотр подов и секретов в namespace:
```bash
kubectl get pods -n students
kubectl get secrets -n students
```
Откат релиза к первой ревизии:
```bash
helm rollback nginx 1 -n students
```
Список релизов:
```bash
helm list
helm list -n students
```
Установка с файлом значений внутри чарта:
```bash
helm upgrade --install nginx test-chart -n students -f test-chart/test-values.yaml
```
Пробный прогон с файлом значений:
```bash
helm upgrade --install nginx test-chart -n students -f test-chart/test-values.yaml --dry-run=server
```
Автоматический деплой через Helm:
```bash
helm upgrade --install $HELM_RELEASE $HELM_CHART --create-namespace -n some_namespace -set image.tag=$IMAGE_TAG

helm upgrade --install $HELM_RELEASE $HELM_CHART --create-namespace -n some_namespace --rollback-on-failur

helm upgrade --install $HELM_RELEASE $HELM_CHART --create-namespace -n some_namespace --cleanup-on-fail
```

Скачивание чарта из репозитория:
```bash
helm pull
```
Запуск тестов релиза:
```bash
helm test nginx -n students
```