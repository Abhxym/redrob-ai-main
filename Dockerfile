# Use the official Python 3.10 slim image
FROM python:3.10-slim

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PORT=7860 \
    HOME=/home/user \
    TRANSFORMERS_CACHE=/home/user/.cache/huggingface \
    HF_HOME=/home/user/.cache/huggingface

# Set working directory
WORKDIR /app

# Install system dependencies (needed for compiling certain dependencies if wheels are missing)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Create a non-root user with UID 1000 (Hugging Face Spaces requirement)
RUN useradd -m -u 1000 user && \
    mkdir -p /home/user/.cache/huggingface && \
    chown -R user:user /home/user

# Copy requirements file first to leverage Docker cache
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application files
COPY --chown=user:user . .

# Create necessary directories with proper permissions
RUN mkdir -p /app/outputs /app/data /home/user/.cache && \
    chown -R user:user /app /home/user

# Switch to the non-root user
USER user

# Set PATH to include user local binaries
ENV PATH=/home/user/.local/bin:$PATH

# Expose the standard Hugging Face Spaces port
EXPOSE 7860

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD curl -f http://localhost:7860/ || exit 1

# Command to run the Flask application
CMD ["python", "app.py"]
