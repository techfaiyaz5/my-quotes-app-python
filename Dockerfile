FROM python:3.9-slim
ENV PYTHONUNBUFFERED=1
WORKDIR /app
RUN pip install flask
COPY . .
# Docker ko batana ki ab hum 8080 use karenge
EXPOSE 8080
CMD ["python", "main.py"]