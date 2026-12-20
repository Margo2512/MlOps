# Apache Airflow в Podman
## Запуск контейнера
podman run -d --name airflow -p 8080:8080 \
  -v ./dags:/opt/airflow/dags:Z \
  -e AIRFLOW__CORE__LOAD_EXAMPLES=False \
  -e AIRFLOW__CORE__SIMPLE_AUTH_MANAGER_ALL_ADMINS=True \
  docker.io/apache/airflow:latest standalone

