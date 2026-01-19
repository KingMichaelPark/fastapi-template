[![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](https://choosealicense.com/licenses/mit/)
[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=fff)](#)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![FastAPI](https://img.shields.io/badge/FastAPI-009485.svg?logo=fastapi&logoColor=white)](#)

# API

An API to return data from a `fastapi` REST API.

The API can be accessed on your local server at `/docs` or `openapi.json`.

## Installation

Install the project dependencies with [uv](https://docs.astral.sh/uv/). This command installs both production and development dependencies.

```bash
uv sync

-- For database migrations
brew install goose # only used to make migration files in migrations/
```

## Development Server

To run the application in development mode with live reloading, execute:

```bash
uv run uvicorn main:app --reload
```

To have a database running as well with it.

```bash
docker-compose up -d
```

## Running Tests

To run tests, use the following command (if you are running tests with the database you need
to run the docker-compose file.):

```bash
uv run pytest

# or
source .venv/bin/activate
pytest
```

## Authors

- [@KingMichaelPark](https.com/www.github.com/KingMichaelPark)
