# Medical Insurance Cost Prediction

Проект предсказывает стоимость медицинской страховки на основе набора данных с Kaggle: [https://www.kaggle.com/datasets/mosapabdelghany/medical-insurance-cost-dataset](https://www.kaggle.com/datasets/mosapabdelghany/medical-insurance-cost-dataset)

Репозиторий содержит:

* `code/` — исходный код (подготовка данных, обучение модели, деплой).

  * `code/models/train_model.py` — скрипт обучения (с логированием в MLflow и сохранением модели в `models/model.skops`).
  * `code/deployment/api` — FastAPI приложение (endpoint `/predict`).
  * `code/deployment/app` — Streamlit UI.
* `data/` — сырые и обработанные данные в формате csv.
* `services/airflow/dags/pipeline.py` — Airflow DAG автоматизации.
* `requirements.txt` — все зависимости (включая Apache Airflow).

---

## Быстрый старт (Linux)

Рекомендуется Python 3.10 (в репозитории используются соответствующие образы). Задачи описаны для локальной разработки.

1. Клонировать проект:

```bash
git clone <URL_вашего_репозитория>
cd medical_insurance_cost_prediction
```

2. Создать и активировать виртуальное окружение:

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Установить зависимости (в `requirements.txt` уже включены `apache-airflow` и `mlflow`):

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

4. Настроить Airflow (перейдите в корень проекта):

```bash
export AIRFLOW_HOME=$PWD/services/airflow
airflow db reset
airflow db init
```

5. Создать администратора Airflow:

```bash
airflow users create \
  --role Admin \
  --username admin \
  --email admin@example.org \
  --firstname admin \
  --lastname admin \
  --password admin
```

6. Запустить Airflow (в двух отдельных терминалах):

```bash
airflow scheduler

airflow webserver
```

По умолчанию Web UI Airflow доступен по адресу: `http://localhost:8080`.

---

## Запуск MLflow UI

Во время обучения метрики и модели логируются в MLflow. Для просмотра выполните в отдельном терминале:

```bash
mlflow ui
```

Откройте `http://localhost:5000` чтобы увидеть записи запусков (tracking UI).

---

## Запуск приложения (локально)

Есть два варианта: вручную (uvicorn + streamlit) или через Docker Compose.

### Вариант A — вручную

1. Запустить API (FastAPI):

```bash
uvicorn code.deployment.api.main:app --host 0.0.0.0 --port 8000
```

2. В другом терминале запустить Streamlit UI:

```bash
streamlit run code/deployment/app/app.py --server.port=8501 --server.address=0.0.0.0
```

Streamlit UI будет доступно по ссылке `http://localhost:8501`.

### Вариант B — Docker Compose


```bash
cd code/deployment
docker-compose up -d --build
```

После успешного запуска:

* API: `http://localhost:8000/predict`
* App (Streamlit): `http://localhost:8501`

---

## Триггер обучения / CI через Airflow

В Airflow доступен DAG `automated_ml_pipeline` (файл: `services/airflow/dags/pipeline.py`).

* Запуск DAG доступен через Web UI (кнопка "Trigger Dag") или через CLI:

```bash
airflow dags list
airflow dags trigger automated_ml_pipeline
```


---

## Как протестировать веб-приложение

1. Убедитесь, что API и Streamlit запущены (см. выше).
2. Откройте `http://localhost:8501` — в форме введите параметры (age, bmi, children, gender, smoker, region) и нажмите **Predict**.

---

## Структура проекта

```
├─ code/
│  ├─ datasets/prepare_data.py
│  ├─ models/train_model.py
│  └─ deployment/
│     ├─ api/  (FastAPI)
│     └─ app/  (Streamlit)
├─ data/
├─ models/
└─ services/airflow/dags/pipeline.py
```

