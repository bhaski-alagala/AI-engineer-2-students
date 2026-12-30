# Official Excalidraw image plus your board name
FROM excalidraw/excalidraw:latest

ARG BOARD_NAME="Bhaskar's Whiteboard"
COPY brand.sh /tmp/brand.sh
RUN sh /tmp/brand.sh "$BOARD_NAME" /usr/share/nginx/html/index.html && rm /tmp/brand.sh
