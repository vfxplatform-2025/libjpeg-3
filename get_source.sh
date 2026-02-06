#!/bin/bash
set -e

VERSION=3.0.2
SRC_DIR="libjpeg-turbo-${VERSION}"
TAR_NAME="${VERSION}.tar.gz"
URL="https://github.com/libjpeg-turbo/libjpeg-turbo/archive/refs/tags/${TAR_NAME}"

mkdir -p source
cd source

if [ ! -f "$TAR_NAME" ]; then
    echo "⬇️ Downloading libjpeg-turbo ${VERSION} from GitHub"
    curl -L -o "$TAR_NAME" "$URL"
fi

if [ ! -d "$SRC_DIR" ]; then
    echo "📦 Extracting..."
    tar -xzf "$TAR_NAME"
    mv "libjpeg-turbo-${VERSION}" "$SRC_DIR"
fi

echo "✅ libjpeg-turbo source ready at source/$SRC_DIR"
