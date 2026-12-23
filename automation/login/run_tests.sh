#!/usr/bin/env bash

# Run from this directory after installing the dependencies and Chromium.
# Optional dependency checks
# .venv/bin/python -m pip check
# .venv/bin/python -m pip list --outdated

.venv/bin/python -m pytest -v --headed --slowmo 250
