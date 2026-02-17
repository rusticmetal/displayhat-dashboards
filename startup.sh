#!/bin/bash
cd /home/raspberrypi/displayhat-dashboards # change this paths to yours that you cloned
source .venv/bin/activate # remove this if you don't use a virtual environment
python -m dashboards.daily-news.dashboard # change this to the specific dashboard you want to use (only one can be used at a time), might need to use python3 or .venv/bin/python