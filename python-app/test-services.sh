#!/usr/bin/env bash
set -o errexit
set -o nounset
set -o pipefail

# use command curl bash
curl -k -X GET https://localhost:5000

