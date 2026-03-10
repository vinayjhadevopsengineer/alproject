# Use Python 3.11 slim
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app folder
COPY app/ ./app

# Expose port
EXPOSE 5000

# Run the Flask app
CMD ["python", "-m", "app"]
