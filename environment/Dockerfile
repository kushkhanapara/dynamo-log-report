# Base image pinned by digest so the agent environment is reproducible.
FROM python:3.13-slim@sha256:bffeb7bd6a85767587059c6ba23e1e9122078e3aa3fa836099171b9bb5a9bb00

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

# Ship only the task input into the agent image. No solution is leaked.
COPY access.log /app/access.log
