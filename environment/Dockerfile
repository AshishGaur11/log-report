# 1. Base Image Pinning
# We changed "FROM python:latest" to a specific SHA256 digest. 
# Harbor requires this so the environment is 100% reproducible and never changes unexpectedly.
FROM python@sha256:e031123e3d85762b141ad1cbc56452ba69c6e722ebf2f042cc0dc86c47c0d8b3

# 2. Install Dependencies
# This installs the testing tools needed by the grading script (pytest and ctrf).
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

# 3. Set Working Directory
# This sets the default folder where the AI agent will do its work.
WORKDIR /app

# 4. Copy Required Files
# We only copy the raw log file that the AI needs to process.
COPY access.log /app/access.log

# 5. Fix the Leak (Removed Code)
# We completely deleted the line `COPY solution_hint.py /app/solution_hint.py`.
# By removing it, the AI can no longer cheat by looking at the answer key.