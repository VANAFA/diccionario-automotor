#!/usr/bin/env bash
# Vista previa local: ./serve.sh y abrí http://localhost:8000
cd "$(dirname "$0")"
exec python3 -m http.server "${1:-8000}"
