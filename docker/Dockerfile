FROM python:3.13.6-alpine AS builder

WORKDIR /src

RUN echo "http://dl-cdn.alpinelinux.org/alpine/v$(cut -d'.' -f1-2 /etc/alpine-release)/community" >> /etc/apk/repositories && \
    apk update

RUN apk add --no-cache build-base cmake ninja

RUN apk add --no-cache \
    nasm \
    zlib-dev \
    libwebp-tools \
    libwebp-dev \
    libjpeg-turbo-dev \
    libpng-dev \
    libavif-dev \
    tiff-dev \
    openjpeg-dev \
    openblas-dev \
    gtk+3.0-dev \
    vips-dev \
    vips \
    fftw-dev \
    giflib-dev \
    librsvg-dev \
    orc-dev

RUN python -m pip install --upgrade pip --break-system-packages && \
    pip install uv --break-system-packages

COPY ./pyproject.toml ./uv.lock ./

RUN uv sync --no-cache --no-group dev


FROM python:3.13.6-alpine AS runtime
LABEL authors="aleksander.marszalki"
LABEL name="image-processing"

RUN apk add --no-cache \
    zlib \
    libwebp-tools \
    libwebp \
    libjpeg-turbo \
    libpng \
    libavif \
    tiff \
    openjpeg \
    openblas \
    gtk+3.0 \
    vips \
    fftw \
    giflib \
    librsvg \
    orc

RUN addgroup -S appgroup && adduser -S appuser -G appgroup

ENV PATH="/src/.venv/bin:/usr/local/bin:$PATH"

WORKDIR /src

COPY --chown=appuser:appgroup ./src .
COPY --from=builder --chown=appuser:appgroup /src/.venv /src/.venv
RUN chmod -R +x /src/.venv/bin/

RUN mkdir /log && chown appuser:appgroup /log

USER appuser

EXPOSE 8080/tcp

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
