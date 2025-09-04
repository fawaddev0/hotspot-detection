#!/bin/bash

# Check if ImageMagick is installed
if ! command -v convert &> /dev/null; then
    echo "❌ ImageMagick 'convert' command not found. Please install it first."
    exit 1
fi

# Convert each GIF to JPG and delete original
for file in *.gif; do
    base="${file%.gif}"
    echo "Converting $file to $base.jpg ..."
    convert "$file" "$base.jpg"

    # Delete the original GIF if conversion was successful
    if [ -f "$base.jpg" ]; then
        rm "$file"
        echo "Deleted $file"
    else
        echo "⚠️ Failed to convert $file"
    fi
done

echo "✅ All GIFs converted to JPGs and originals deleted."
