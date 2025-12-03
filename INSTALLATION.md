# Installation Guide - Windows

## 🎯 Quick Setup (Easiest Method)

### Option 1: Automated Setup (Recommended)

1. **Open Windows File Explorer** and navigate to:
   ```
   C:\Users\bubun\CascadeProjects\arduino-jupyter
   ```

2. **Double-click `setup.bat`**
   - This will install all dependencies automatically
   - A command window will open showing progress
   - Wait for "Setup Complete!" message

3. **Double-click `launch.bat`** to start Jupyter
   - Your browser will open automatically
   - Click on `thermal_viewer.ipynb`
   - Click **Cell → Run All**
   - Start using the viewer!

---

## 🔧 Manual Setup (If Automated Fails)

### Step 1: Verify Python Installation

Open **Command Prompt** (Win+R, type `cmd`, press Enter) and run:
```cmd
python --version
```

You should see: `Python 3.12.3` or similar

**If Python is not installed:**
1. Download from: https://www.python.org/downloads/
2. **Important**: Check "Add Python to PATH" during installation
3. Restart Command Prompt and try again

### Step 2: Install Dependencies

In Command Prompt, navigate to the project folder:
```cmd
cd C:\Users\bubun\CascadeProjects\arduino-jupyter
```

Install packages:
```cmd
python -m pip install --upgrade pip
python -m pip install jupyter plotly pandas numpy ipywidgets notebook
```

### Step 3: Enable Jupyter Widgets

```cmd
python -m jupyter nbextension enable --py widgetsnbextension
```

### Step 4: Test the Installation

```cmd
python test_data_loader.py
```

You should see: `✅ All tests passed successfully!`

### Step 5: Launch Jupyter

```cmd
jupyter notebook
```

Your browser will open. Navigate to `thermal_viewer.ipynb` and open it.

---

## 🚀 First Use

### In the Jupyter Notebook:

1. **Run all cells**: Click **Cell → Run All** from the menu

2. **Load your data**:
   - You'll see a directory input field
   - Default path should already be filled in:
     ```
     C:\Users\bubun\CascadeProjects\Thermal-Monitoring\thermal_data\raw_data
     ```
   - Click **"Load Directory"**
   - You should see: "✓ Found XXX thermal CSV files"

3. **View your data**:
   - Use **Previous/Next** buttons to navigate
   - Try switching to **Arbitrary** mode
   - Toggle **Sync Colorscales** checkbox
   - Explore the statistics panel

---

## 🐛 Troubleshooting

### Issue: "Python is not recognized"

**Solution**: Python is not in your PATH
1. Reinstall Python from https://www.python.org/downloads/
2. During installation, CHECK "Add Python to PATH"
3. Restart Command Prompt

### Issue: "pip is not recognized"

**Solution**:
```cmd
python -m ensurepip --upgrade
```

### Issue: "No module named 'pandas'" (or other module)

**Solution**: Reinstall dependencies
```cmd
python -m pip install --force-reinstall jupyter plotly pandas numpy ipywidgets notebook
```

### Issue: Widgets not showing in Jupyter

**Solution**: Enable nbextension
```cmd
jupyter nbextension enable --py widgetsnbextension
jupyter notebook
```

Then restart the Jupyter kernel: **Kernel → Restart & Run All**

### Issue: "No directory loaded" or "No files found"

**Solution**: Check your path
- In Windows, paths use backslashes: `C:\Users\...`
- In WSL/Linux paths use forward slashes: `/mnt/c/Users/...`
- Since you're using Windows, use:
  ```
  C:\Users\bubun\CascadeProjects\Thermal-Monitoring\thermal_data\raw_data
  ```

### Issue: Jupyter doesn't open in browser

**Solution**: Copy the URL from the terminal
1. Look for a line like: `http://localhost:8888/?token=...`
2. Copy and paste that into your browser

---

## 📂 Directory Structure After Installation

```
C:\Users\bubun\CascadeProjects\arduino-jupyter\
├── setup.bat                  ← Double-click to install
├── launch.bat                 ← Double-click to launch Jupyter
├── thermal_viewer.ipynb       ← The main notebook
├── requirements.txt
├── test_data_loader.py
├── README.md
├── QUICKSTART.md
├── INSTALLATION.md            ← This file
└── utils\
    ├── __init__.py
    └── data_loader.py
```

---

## 🎓 What Gets Installed

The setup installs these Python packages:

| Package | Purpose |
|---------|---------|
| `jupyter` | Runs the notebook environment |
| `plotly` | Creates interactive visualizations |
| `pandas` | Loads and processes CSV data |
| `numpy` | Handles numerical arrays |
| `ipywidgets` | Creates interactive controls |
| `notebook` | Jupyter notebook interface |

**Total size**: ~200-300 MB

---

## ✅ Verify Installation

Run this test to verify everything works:

```cmd
cd C:\Users\bubun\CascadeProjects\arduino-jupyter
python test_data_loader.py
```

Expected output:
```
============================================================
Testing D6T-32L-01A Data Loader
============================================================

[1] Testing get_csv_files...
   ✓ Found XXX CSV files
   ...

✅ All tests passed successfully!
============================================================
```

---

## 🔄 Updating

To update the packages later:
```cmd
python -m pip install --upgrade jupyter plotly pandas numpy ipywidgets notebook
```

---

## 🆘 Still Having Issues?

1. **Restart your computer** (fixes PATH issues)
2. **Run Command Prompt as Administrator**
3. Check that you're in the correct directory:
   ```cmd
   cd C:\Users\bubun\CascadeProjects\arduino-jupyter
   dir
   ```
   You should see `thermal_viewer.ipynb` in the list

4. Try running Python directly:
   ```cmd
   python
   >>> import pandas
   >>> import plotly
   >>> print("Success!")
   >>> exit()
   ```

---

## 🎉 Success Checklist

- [ ] Python 3.12+ installed
- [ ] All pip packages installed
- [ ] Jupyter nbextension enabled
- [ ] Test script runs successfully
- [ ] Jupyter notebook launches
- [ ] thermal_viewer.ipynb opens
- [ ] All cells run without errors
- [ ] Directory loads your CSV files
- [ ] Visualizations display correctly

Once all checked, you're ready to analyze thermal data! 🌡️
