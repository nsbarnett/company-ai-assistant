# Give me a tiny computer with Python 3.11
FROM python:3.11

# Inside container: /app becomes your project folder.
WORKDIR /app

# Copy requirements from your machine into the container.
COPY requirements.txt .

# Install packages
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Start command. When container starts: uvicorn main:app runs automatically.
# Listen on ALL network interfaces (0.0.0.0, because traffic comes from outside the container.
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]