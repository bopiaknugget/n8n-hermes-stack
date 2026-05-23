#!/usr/bin/env sh
set -eu

docker exec -it n8n sh -lc 'wget -qO- http://hermes:3000/health'
