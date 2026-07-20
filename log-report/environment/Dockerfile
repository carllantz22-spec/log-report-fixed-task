# Base image pinned by digest for reproducibility (python:3.12-slim-bookworm).
FROM python@sha256:d50fb7611f86d04a3b0471b46d7557818d88983fc3136726336b2a4c657aa30b

# Verifier dependencies are baked in so the task grades offline (no network at run time).
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

# Only the task input is provided to the agent. No reference solution is shipped.
COPY access.log /app/access.log
