# 1. Start from a small official Python image
FROM python:3.12-slim

# 2. All following commands run inside /app in the container
WORKDIR /app

# 3. Copy only requirements first, so this layer is cached
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Now copy the rest of the code
COPY . .

# 5. Document the port the app listens on
EXPOSE 5000

# 6. Start the app with gunicorn (a production web server)
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:create_app()"]