#!/bin/bash
set -e

echo "=============================================="
echo "  Lion King Builder — macOS Build Script"
echo "=============================================="

# Check macOS
if [[ "$(uname)" != "Darwin" ]]; then
    echo "ERROR: This script must be run on macOS."
    exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

APP_NAME="LionKingBuilder"
APP_BUNDLE="${APP_NAME}.app"
DMG_NAME="LionKingBuilder"
BUILD_DIR="build_mac"
DIST_DIR="dist_mac"

echo ""
echo "[1/8] Checking Python3..."
if ! command -v python3 &> /dev/null; then
    echo "Python3 not found. Installing via Homebrew..."
    if ! command -v brew &> /dev/null; then
        echo "Homebrew not found. Installing..."
        /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    fi
    brew install python3
fi
echo "  Python3: $(python3 --version)"

echo ""
echo "[2/8] Creating virtual environment..."
python3 -m venv venv_mac
source venv_mac/bin/activate

echo ""
echo "[3/8] Installing dependencies..."
pip install --upgrade pip
pip install flask python-pptx pyinstaller

echo ""
echo "[4/8] Building with PyInstaller..."
pyinstaller \
    --onedir \
    --windowed \
    --name "$APP_NAME" \
    --noconfirm \
    --clean \
    --add-data "templates:templates" \
    --add-data "static:static" \
    app.py

echo ""
echo "[5/8] Creating .app bundle structure..."
APP_PATH="${DIST_DIR}/${APP_BUNDLE}"
CONTENTS="${APP_PATH}/Contents"
MACOS_DIR="${CONTENTS}/MacOS"
RESOURCES_DIR="${CONTENTS}/Frameworks"

mkdir -p "$MACOS_DIR"
mkdir -p "$RESOURCES_DIR"

# Move PyInstaller output into .app
PYINST_DIR="${DIST_DIR}/${APP_NAME}"

# Copy executable
cp "${PYINST_DIR}/${APP_NAME}" "${MACOS_DIR}/${APP_NAME}"
chmod +x "${MACOS_DIR}/${APP_NAME}"

# Copy _internal (dependencies)
cp -R "${PYINST_DIR}/_internal" "${MACOS_DIR}/_internal"

# Copy Info.plist
cp Info.plist "${CONTENTS}/Info.plist"

# Copy templates and static to Resources (for Flask to find)
mkdir -p "${CONTENTS}/Resources"
cp -R templates "${CONTENTS}/Resources/templates"
cp -R static "${CONTENTS}/Resources/static"
mkdir -p "${CONTENTS}/Resources/exports"

echo ""
echo "[6/8] Creating PkgInfo..."
echo -n "APPL????" > "${CONTENTS}/PkgInfo"

echo ""
echo "[7/8] Creating .dmg..."
chmod +x create_dmg.sh
./create_dmg.sh

echo ""
echo "[8/8] Cleaning up..."
deactivate
echo ""
echo "=============================================="
echo "  BUILD COMPLETE!"
echo "  .app: ${SCRIPT_DIR}/${APP_PATH}"
echo "  .dmg: ${SCRIPT_DIR}/${DIST_DIR}/${DMG_NAME}.dmg"
echo "=============================================="
