# Water Analytics Dashboard - deployable image
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY app.py .
COPY processing/ processing/
COPY dashboard/ dashboard/
COPY ml/ ml/
COPY sample_data/ sample_data/

# Expose Streamlit default port
EXPOSE 8501

# Listen on all interfaces so the app is reachable when deployed
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
