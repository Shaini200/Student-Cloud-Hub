# Use official Python runtime as base image
FROM python:3.11-slim

# Set working directory in container
WORKDIR /app

# Copy requirements file
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files (Ensure main.py and index.html are in the same folder)
COPY main.py .
COPY index.html .

# Expose port 8080
EXPOSE 8080

# Set environment variable for port
ENV PORT=8080

# Command to run the application - Updated to main.py
CMD ["python", "main.py"]