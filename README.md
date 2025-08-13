# image-processing-comparison
This repository contains a basic application to compare the time and memory usage for processing a single file between OpenCV, libvips, and Pillow.

## Overview
The purpose of this project is to provide a Docker image template for further implementations.

## Features
- Dockerized Alpine image with installed image processing dependencies,
- FastAPI framework for endpoint interface,
- Template based on the UV package manager with standard CI/CD Git tools.

## Requirements
- Python 3.13.6 with UV package manager
- Docker Desktop / Docker + Compose


## Getting Started (Windows)
### Deploy
1. Clone the repository:
      ```powershell
      git clone https://github.com/Cybernetic-Ransomware/___.git
      ```
2. Set .env file based on the template.
3. Run using Docker:
      ```powershell
      docker-compose -f .\docker\docker-compose.yml up --build -d
      ```
### Dev-instance
1. Clone the repository:
      ```powershell
      git clone https://github.com/Cybernetic-Ransomware/___.git
      ```
2. Set .env file based on the template.
3. Install UV:
      ```powershell
      pip install uv
      ```
4. Install dependencies:
      ```powershell
      uv sync
      ```
5. Install pre-commit hooks:
      ```powershell
      uv run pre-commit install
      uv run pre-commit autoupdate
      uv run pre-commit run --all-files
      ```
6. Run the application locally:
      ```powershell
      uv run uvicorn src.main:app --host 0.0.0.0 --port 8080 --reload
      ```

## Testing
#### Pytest
```powershell
uv sync --extra dev
uv run pytest
```

#### Ruff
```powershell
uv sync --extra dev
uv run ruff check
```
or as a standalone tool:
```powershell
uvx ruff check
```

#### Mypy
```powershell
uv sync --extra dev
uv run mypy .\src\
```
or as a standalone tool:
```powershell
uvx mypy .\src\
```

## Docker Images & New Dockerfile

This branch introduces the following updates:

* **New Dockerfile-simple**: a lightweight template base with a reduced set of dependencies.
* **Prebuilt Docker image on DockerHub**: ready-to-use image for faster deployment.

### Available Image

* **Template base image** (without installed requirements, based on [Dockerfile-simple](docker/Dockerfile-simple)`):

```bash
docker pull cyberneticransomware/python-image-processing:1.0.0
```

This image is a template and can be used directly or as a starting point for further development.


## Useful links and documentation
- Dockerhub image: [Dockerhub](https://hub.docker.com/repository/docker/cyberneticransomware/python-image-processing/general)
