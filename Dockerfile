FROM python:3.12-slim
WORKDIR /app
COPY backend ./backend
COPY data ./data
CMD ["python","backend/app.py"]
