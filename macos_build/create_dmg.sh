#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

APP_NAME="LionKingBuilder"
APP_BUNDLE="${APP_NAME}.app"
DIST_DIR="dist_mac"
DMG_DIR="dmg_temp"
DMG_NAME="LionKingBuilder"
DMG_VOLUME="Lion King Builder"

APP_PATH="${DIST_DIR}/${APP_BUNDLE}"
DMG_FINAL="${DIST_DIR}/${DMG_NAME}.dmg"

echo "Creating DMG: ${DMG_FINAL}"

# Clean old DMG
rm -f "$DMG_FINAL"

# Create temp DMG folder
rm -rf "$DMG_DIR"
mkdir -p "$DMG_DIR"

# Copy .app into DMG folder
cp -R "$APP_PATH" "${DMG_DIR}/${APP_BUNDLE}"

# Create Applications symlink
ln -s /Applications "${DMG_DIR}/Applications"

# Create README
cat > "${DMG_DIR}/README.txt" << 'EOF'
Lion King Presentation Builder
===============================

To install:
1. Drag LionKingBuilder.app to the Applications folder
2. On first launch, right-click the app and select "Open"
   (macOS Gatekeeper will ask for confirmation)
3. The app will open http://127.0.0.1:5000 in your browser

To use:
- Edit slides in the browser
- Export as PPTX for Canva
- Export/Import project as JSON

Press Ctrl+C in the terminal to stop the server.
EOF

# Calculate size
SIZE=$(du -sm "$DMG_DIR" | cut -f1)
SIZE=$((SIZE + 20))

# Create DMG
hdiutil create \
    -volname "$DMG_VOLUME" \
    -srcfolder "$DMG_DIR" \
    -ov \
    -format UDZO \
    -size ${SIZE}m \
    "$DMG_FINAL"

# Clean temp
rm -rf "$DMG_DIR"

echo "DMG created: ${DMG_FINAL}"
echo "Size: $(du -sh "$DMG_FINAL" | cut -f1)"
