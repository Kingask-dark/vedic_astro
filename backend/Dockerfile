FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Install system dependencies for pyswisseph
RUN apt-get update && \
    apt-get install -y --no-install-recommends gcc build-essential && \
    rm -rf /var/lib/apt/lists/*

# Copy and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Download Swiss Ephemeris data files for high precision
RUN mkdir -p /usr/share/swisseph/ephe && \
    python -c "import swisseph as swe; swe.set_ephe_path('/usr/share/swisseph/ephe')"

# Copy application source
COPY . .

# Expose port
EXPOSE 8000

# Run with uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
