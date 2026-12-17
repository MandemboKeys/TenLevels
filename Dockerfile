# Build:  docker build -t tenlevels .
# Tests:  docker run --rm tenlevels                      (headless, default command)
# Play:   docker run --rm -e DISPLAY=$DISPLAY -v /tmp/.X11-unix:/tmp/.X11-unix \
#                    -v tenlevels-data:/data tenlevels python -m tenlevels   (Linux with X11)
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    SDL_VIDEODRIVER=dummy \
    SDL_AUDIODRIVER=dummy \
    TENLEVELS_HOME=/data

WORKDIR /app
COPY pyproject.toml requirements.txt README.md ./
COPY tenlevels ./tenlevels
COPY tests ./tests
RUN pip install --no-cache-dir -e ".[dev]" && mkdir -p /data

# Default: run the unit tests without a display.
CMD ["python", "-m", "pytest", "-q"]
