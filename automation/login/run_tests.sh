#!/usr/bin/env bash


#Notes:

#it's an incomplete script actually
#it won't set up the environment and check the dependencies

#.venv/bin/python -m pip check
#.venv/bin/python -m pip list --outdated
#.venv/bin/python -m pip install --upgrade pytest-base-url



.venv/bin/python -m pytest -v --headed --slowmo 250  
