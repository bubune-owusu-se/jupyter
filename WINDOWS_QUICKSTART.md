# Windows Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Method 1: Automated Setup (Recommended)

1. **Open File Explorer** (Win+E)

2. **Navigate to:**
   ```
   C:\Users\bubun\CascadeProjects\arduino-jupyter
   ```

3. **Double-click** `setup.bat`
   - A black window will open
   - Wait for "Setup Complete!" message
   - Press any key to close

4. **Double-click** `launch.bat`
   - Your browser will open automatically
   - You'll see a Jupyter file browser

5. **Click** `thermal_viewer.ipynb`

6. **In the notebook**, click the menu:
   ```
   Cell → Run All
   ```

7. **Done!** The viewer is ready. Click "Load Directory" button to start.

---

### Method 2: Manual Setup (If Automated Fails)

#### Step 1: Open Command Prompt
- Press `Win+R`
- Type `cmd`
- Press Enter

#### Step 2: Navigate to Project
```cmd
cd C:\Users\bubun\CascadeProjects\arduino-jupyter
```

#### Step 3: Install Packages
```cmd
python -m pip install jupyter plotly pandas numpy ipywidgets notebook
```
Wait for installation to complete (2-3 minutes)

#### Step 4: Enable Widgets
```cmd
python -m jupyter nbextension enable --py widgetsnbextension
```

#### Step 5: Test Installation (Optional)
```cmd
python test_data_loader.py
```
You should see: `✅ All tests passed successfully!`

#### Step 6: Launch Jupyter
```cmd
jupyter notebook
```

#### Step 7: In Your Browser
1. Click `thermal_viewer.ipynb`
2. Click menu: `Cell → Run All`
3. Wait for all cells to execute
4. Click "Load Directory" button

---

## 📂 Default Data Location

The notebook is pre-configured with:
```
C:\Users\bubun\CascadeProjects\Thermal-Monitoring\thermal_data\raw_data
```

Just click **"Load Directory"** and it should find your thermal CSV files automatically.

---

## 🎮 How to Use

### Quick Navigation
- Click **Next ▶** to advance one frame
- Click **◀ Previous** to go back one frame
- Watch the three panels update:
  - Top-left: Current frame (n)
  - Top-right: Next frame (n+1)
  - Bottom: Temperature difference

### Mode Switching
Click the **Mode** toggle to switch between:
- **Consecutive**: Compare sequential frames (n and n+1)
- **Arbitrary**: Pick any two frames to compare

### Color Scale Sync
Check the **☐ Sync Colorscales** box to:
- ✓ Use same temperature scale for both frames
- ✗ Let each frame auto-scale independently (default)

---

## 🎯 Success Checklist

You'll know it's working when you see:
- ✅ "✓ Imports successful" message
- ✅ Directory selection widget
- ✅ "✓ Found XXX thermal CSV files" after loading
- ✅ Three colored heatmaps displayed
- ✅ Statistics table showing temperatures
- ✅ Previous/Next buttons working

---

## ❌ Troubleshooting

### "Python is not recognized"
**Fix:** Install Python from https://www.python.org/downloads/
- During installation, CHECK ✓ "Add Python to PATH"
- Restart Command Prompt

### "No module named 'pandas'"
**Fix:**
```cmd
cd C:\Users\bubun\CascadeProjects\arduino-jupyter
python -m pip install pandas numpy plotly jupyter ipywidgets notebook
```

### Jupyter doesn't open browser
**Fix:** Look in Command Prompt for a line like:
```
http://localhost:8888/?token=abc123...
```
Copy and paste that URL into your browser

### Widgets don't show in notebook
**Fix:**
```cmd
python -m jupyter nbextension enable --py widgetsnbextension
```
Then in Jupyter: `Kernel → Restart & Run All`

### "No files found" error
**Fix:** Make sure the path uses backslashes:
```
C:\Users\bubun\CascadeProjects\Thermal-Monitoring\thermal_data\raw_data
```
NOT forward slashes: `C:/Users/...`

### Cells won't run
**Fix:** In Jupyter menu, click:
```
Kernel → Restart & Run All
```

---

## 🔄 Stop and Restart

### To Stop Jupyter:
- In the Command Prompt window, press `Ctrl+C`
- Type `y` and press Enter

### To Restart:
- Double-click `launch.bat` again
OR
- In Command Prompt:
  ```cmd
  cd C:\Users\bubun\CascadeProjects\arduino-jupyter
  jupyter notebook
  ```

---

## 💡 Pro Tips

1. **Keep Command Prompt open** while using Jupyter
   - The black window must stay open
   - Don't close it until you're done

2. **Bookmark your notebook**
   - The URL is usually: `http://localhost:8888/notebooks/thermal_viewer.ipynb`

3. **Use keyboard shortcuts**
   - `Shift+Enter`: Run current cell and move to next
   - `Ctrl+Enter`: Run current cell and stay

4. **Save your work**
   - Jupyter auto-saves, but you can manually save:
   - Click the floppy disk icon OR press `Ctrl+S`

---

## 📊 Understanding the Visualization

### Color Scales
- **Heatmaps** (Frame 1 & 2): Yellow → Red → Black
  - Bright = Hot
  - Dark = Cool

- **Delta** (bottom): Blue ← White → Red
  - Blue = Cooling (negative change)
  - White = No change (0°C)
  - Red = Heating (positive change)

### Statistics Table
For each frame and delta:
- **Min**: Coldest temperature
- **Max**: Hottest temperature
- **Mean**: Average temperature
- **Std Dev**: Temperature variation

---

## 🎓 Example Workflow

1. **Launch** the viewer (double-click `launch.bat`)
2. **Load** your data directory
3. **Browse** through frames with Previous/Next
4. **Notice** an interesting temperature change?
5. **Switch** to Arbitrary mode
6. **Select** those specific frames from dropdowns
7. **Analyze** the delta and statistics
8. **Toggle** sync colorscales to compare absolute vs relative

---

## 📁 File Reference

| File | Purpose |
|------|---------|
| `setup.bat` | One-time installation |
| `launch.bat` | Start Jupyter |
| `thermal_viewer.ipynb` | Main application |
| `test_data_loader.py` | Verify installation |
| `requirements.txt` | Package list |

---

## 🆘 Need More Help?

See these detailed guides:
- `INSTALLATION.md` - Complete installation troubleshooting
- `README.md` - Full feature documentation
- `SETUP_INSTRUCTIONS.txt` - Simple text guide

---

## ✅ You're Ready!

**Next Steps:**
1. Double-click `setup.bat` (first time only)
2. Double-click `launch.bat`
3. Open `thermal_viewer.ipynb`
4. Click `Cell → Run All`
5. Start analyzing your thermal data!

**Enjoy exploring your thermal imaging data!** 🌡️📊
