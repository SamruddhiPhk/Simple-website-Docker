
# 1. Base Image
FROM python:3.14-slim

# 2. Environment Configuration
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Working Directory
WORKDIR /app

# 4. Copy and Install Dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy Application Files
COPY . .

# 6. Expose Application Port
EXPOSE 5000

# 7. Start Flask Application
CMD ["python", "app.py"]

