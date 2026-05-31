# Lion King Builder — macOS Build Instructions

## Option A: Build on your Mac (Manual)

### Prerequisites
- macOS 10.13+ (High Sierra or later)
- Internet connection

### Steps

1. Copy the `macos_build/` folder to your Mac (via USB, AirDrop, etc.)

2. Open Terminal and navigate to the folder:
   ```bash
   cd /path/to/macos_build
   ```

3. Make scripts executable:
   ```bash
   chmod +x build_macos.sh create_dmg.sh
   ```

4. Run the build script:
   ```bash
   bash build_macos.sh
   ```

5. The script will:
   - Check for Python3 (install via Homebrew if needed)
   - Create a virtual environment
   - Install Flask, python-pptx, PyInstaller
   - Build the .app bundle
   - Create the .dmg file

6. Find the result:
   - `.app`: `dist_mac/LionKingBuilder.app`
   - `.dmg`: `dist_mac/LionKingBuilder.dmg`

### Installing the App

1. Open `LionKingBuilder.dmg`
2. Drag `LionKingBuilder.app` to `Applications`
3. On first launch: **right-click** the app → **Open** (macOS Gatekeeper)
4. The app starts a local server and opens `http://127.0.0.1:5000`

---

## Option B: GitHub Actions (Cloud Build)

### Prerequisites
- GitHub account

### Steps

1. Create a new GitHub repository

2. Push this project:
   ```bash
   cd /path/to/presy_app
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git push -u origin main
   ```

3. Go to your repo on GitHub → **Actions** tab

4. The workflow "Build macOS DMG" will run automatically

5. Or trigger manually: **Actions** → **Build macOS DMG** → **Run workflow**

6. When complete: download the `LionKingBuilder-macOS` artifact (contains .dmg)

### Workflow Triggers
- **Automatic**: push to `main` (only when `macos_build/` files change)
- **Manual**: Go to Actions → Run workflow button

---

## Usage

Once the app is running:

1. Open `http://127.0.0.1:5000` in your browser
2. Click slides in the left panel to navigate
3. **Double-click** text to edit inline
4. **Drag** elements to reposition
5. Use the right panel to change colors, fonts, sizes
6. **Export PPTX** → download for Canva import
7. **Export/Import JSON** → save/load projects

## Troubleshooting

**"App is damaged" error:**
```bash
xattr -cr /Applications/LionKingBuilder.app
```

**Port 5000 already in use:**
```bash
lsof -ti:5000 | xargs kill -9
```

**Browser doesn't open automatically:**
- Manually go to `http://127.0.0.1:5000`

**To stop the server:**
- Press `Ctrl+C` in Terminal, or close the Terminal window
