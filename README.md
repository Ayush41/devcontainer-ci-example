# Dev Container CI Example

[![CI](https://github.com/YOUR_USERNAME/devcontainer-ci-example/actions/workflows/ci.yml/badge.svg)](https://github.com/YOUR_USERNAME/devcontainer-ci-example/actions/workflows/ci.yml)

A practical example demonstrating how to integrate **Development Containers (Dev Containers)** into CI/CD pipelines using GitHub Actions and Azure Pipelines.

This project explores building development containers in CI, running automated tests inside them, reusing container images through caching, and publishing pre-built images to container registries.

## Overview

Dev Containers provide consistent, reproducible development environments using containerization.

This repository demonstrates how to extend that consistency beyond local development and into automated CI/CD workflows.

## What This Project Demonstrates

- Building Dev Containers in CI environments.
- Running automated tests inside development containers.
- Integrating Dev Containers with GitHub Actions.
- Integrating Dev Containers with Azure Pipelines.
- Reusing container images through registry caching.
- Publishing development container images to GitHub Container Registry (GHCR).
- Using the Dev Container CLI for local development and testing.

## Tech Stack

| Technology | Purpose |
|---|---|
| Docker | Containerization |
| Dev Containers | Consistent development environments |
| Dev Container CLI | Local container management |
| GitHub Actions | CI automation |
| Azure Pipelines | CI automation |
| GitHub Container Registry | Container image storage |
| Python | Sample application |
| Pytest | Automated testing |

## Project Structure

```text
devcontainer-ci-example/
│
├── .devcontainer/
│   ├── devcontainer.json
│   └── Dockerfile
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── src/
│   ├── __init__.py
│   └── app.py
│
├── tests/
│   └── test_app.py
│
├── requirements.txt
├── azure-pipelines.yml
├── .gitignore
├── LICENSE
└── README.md
