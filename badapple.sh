#!/bin/bash

# Path to your Python script
SCRIPT="/home/<user>/path/to/badappleascii/convert_to_ascii.py"

# Path to the video (pass it as an argument or default to a file)
VIDEO="${1:-/home/<user>/path/to/video.mp4}"

# Run the Python script with the video
python3 "$SCRIPT" "$VIDEO"
