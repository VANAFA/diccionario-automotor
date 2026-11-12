#!/usr/bin/env bash
# Pasa las fotos de originales/ a imagenes/*.webp (1200 px máx., sin metadatos).
# Usa Docker porque el Pillow de la compu no lee AVIF.
set -euo pipefail
cd "$(dirname "$0")"
docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp \
  -v "$PWD/originales:/in:ro" -v "$PWD/imagenes:/out" -v "$PWD/convertir_fotos.py:/c.py:ro" \
  python:3.13-slim sh -c 'pip install -q --disable-pip-version-check --user pillow 2>/dev/null; python /c.py'
