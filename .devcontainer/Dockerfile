FROM mcr.microsoft.com/devcontainers/python:1-3.12-bookworm

# Lets the tests prove they are running inside this dev container.
ENV IN_DEVCONTAINER=true

# Installing dependencies in the image means the layer is cached between CI runs.
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt
