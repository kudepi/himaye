#!/bin/bash
cd "$(dirname "$0")/.."; node_modules/.bin/esbuild src/viewer.js --bundle --format=esm --outfile=build/viewer.js --log-level=warning
