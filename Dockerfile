from python:3.10
workdir /app
copy requirements.txt .
run pip install --no-cache-dir -r requirements.txt
copy . .
cmd ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
