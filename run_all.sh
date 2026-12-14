#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
python3 -m unittest discover -v
python3 -m examples.human_review
python3 -m adamson_ibt quote --people 2000 --seats 20 --sector government --deployment human_approval
