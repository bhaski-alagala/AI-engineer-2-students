#!/bin/sh
# Usage: brand.sh "Board name" path/to/index.html
# Changes the browser tab title and adds a name label at the bottom of the page.
# The name must not contain | & < > or \
set -e
NAME="$1"
FILE="$2"
STYLE="position:fixed;bottom:64px;left:50%;transform:translateX(-50%);z-index:100;pointer-events:none;padding:4px 12px;border-radius:8px;background:#6965db;color:#fff;font:600 14px sans-serif;white-space:nowrap"

sed -i "s|<title>[^<]*</title>|<title>$NAME</title>|" "$FILE"
sed -i "s|</body>|<div style=\"$STYLE\">$NAME</div></body>|" "$FILE"

# Fail the image build if the name was not added
grep -q "<title>$NAME</title>" "$FILE"
grep -q ">$NAME</div></body>" "$FILE"
