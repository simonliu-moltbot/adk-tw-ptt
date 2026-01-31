FROM python:3.11-slim

WORKDIR /app

# Install system dependencies if needed (e.g. curl)
RUN apt-get update && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project code
COPY . .

# Expose port
EXPOSE 8000

# Run ADK Web UI
# The agent is in 'adk_tw_ptt' package, but we run from root
CMD ["adk", "web", "adk_tw_ptt", "--port", "8000", "--host", "0.0.0.0"]
