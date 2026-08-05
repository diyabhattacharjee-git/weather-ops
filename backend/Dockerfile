# ---- Base image ----
# Slim = smaller image, faster builds, smaller attack surface
FROM python:3.12-slim

# ---- Set working directory inside the container ----
WORKDIR /app

# ---- Install dependencies first (before copying code) ----
# This is a Docker caching trick: if only your code changes (not requirements.txt),
# Docker reuses the cached dependency layer instead of reinstalling everything.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ---- Now copy the rest of the backend code ----
COPY . .

# ---- Document which port this container listens on ----
EXPOSE 5000

# ---- Run with Gunicorn instead of Flask's dev server ----
# app:app means: in app.py, use the variable named "app" (our Flask instance)
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]