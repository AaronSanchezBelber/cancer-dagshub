FROM python:3.9-slim

WORKDIR /app

COPY . /app

RUN pip install --no-cache-dir \
    scikit-learn==1.8.0 \
    flask \
    numpy \
    pandas \
    joblib \
    -e .

EXPOSE 5000

CMD ["python", "application.py"]

