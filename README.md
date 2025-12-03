# D6T-32L-01A Thermal Data Viewer

Interactive Jupyter notebook for viewing and comparing thermal imaging data from the Omron D6T-32L-01A sensor (32x32 thermal array).

## Features

- **Three-Panel Visualization**: View two thermal frames side-by-side with delta visualization below
- **Consecutive Mode**: Navigate through sequential frames (n and n+1) with Previous/Next buttons
- **Arbitrary Mode**: Select any two frames to compare using dropdown menus
- **Colorscale Synchronization**: Toggle between independent and synchronized color scales
- **Statistics Panel**: Real-time display of min, max, mean, and standard deviation for each frame
- **Interactive Plots**: Zoom, pan, and hover over data points with Plotly

## Project Structure

```
arduino-jupyter/
├── thermal_viewer.ipynb    # Main Jupyter notebook
├── requirements.txt         # Python dependencies
├── README.md                # This file
└── utils/
    ├── __init__.py
    └── data_loader.py      # Data loading utilities
```

## Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd /mnt/c/Users/bubun/CascadeProjects/arduino-jupyter
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch Jupyter Notebook**:
   ```bash
   jupyter notebook
   ```

4. **Open `thermal_viewer.ipynb`** in your browser

## Usage

### Getting Started

1. **Run all cells** in the notebook (Cell → Run All)
2. **Enter directory path** containing your thermal CSV files
   - Example: `/mnt/c/Users/bubun/CascadeProjects/Thermal-Monitoring/thermal_data/raw_data`
3. **Click "Load Directory"** to scan for CSV files
4. The viewer will display the first two frames automatically

### Consecutive Mode (Default)

- Use **Previous/Next buttons** to navigate through sequential frame pairs
- Each click advances by one frame
- Previous button disabled at first frame
- Next button disabled at second-to-last frame

### Arbitrary Mode

1. Switch mode using the **Mode toggle** button
2. Use **two dropdown menus** to select any frames to compare
3. Frames update immediately when selection changes

### Colorscale Synchronization

- **Unchecked (default)**: Each frame uses independent color scales for maximum contrast
- **Checked**: Both frames use the same min/max range for absolute temperature comparison

## Data Format

The viewer expects CSV files from the D6T-32L-01A sensor with the following format:

```csv
Row,Column,Temperature
0,0,19.2
0,1,17.1
...
31,31,22.5
```

- **1024 rows** of data (32x32 grid)
- **Row values**: 0-31
- **Column values**: 0-31
- **Temperature**: Celsius
- **File naming convention**: `thermal_YYYYMMDD_HHMMSS_raw.csv`

## Visualization Details

### Three-Panel Layout

1. **Top-Left**: Frame 1 heatmap
2. **Top-Right**: Frame 2 heatmap
3. **Bottom (full-width)**: Delta visualization (Frame 2 - Frame 1)

### Color Scales

- **Heatmaps**: 'Hot' colorscale (yellow → red → black)
- **Delta**: 'RdBu_r' diverging colorscale
  - Blue/Purple: Cooling (negative temperature change)
  - White: No change (0°C difference)
  - Red/Orange: Heating (positive temperature change)

## Statistics Panel

For each frame and the delta, the viewer displays:
- **Min**: Minimum temperature (°C)
- **Max**: Maximum temperature (°C)
- **Mean**: Average temperature (°C)
- **Std Dev**: Standard deviation (°C)

## Troubleshooting

### "No directory loaded" message
- Verify the directory path is correct
- Ensure the directory contains CSV files matching the pattern `thermal_*_raw.csv`

### "Expected 1024 readings" error
- CSV file is corrupted or incorrectly formatted
- Verify file has exactly 1024 data rows + 1 header row

### Import errors
- Install all dependencies: `pip install -r requirements.txt`
- Restart Jupyter kernel: Kernel → Restart & Run All

### Plots not displaying
- Ensure all cells are executed in order
- Check that `ipywidgets` extension is enabled:
  ```bash
  jupyter nbextension enable --py widgetsnbextension
  ```

## Sample Data

Test the viewer with sample data from:
```
/mnt/c/Users/bubun/CascadeProjects/Thermal-Monitoring/thermal_data/raw_data
```

This directory contains hundreds of thermal CSV files captured from the D6T-32L-01A sensor.

## Technical Details

### Dependencies

- Python 3.7+
- jupyter
- plotly >= 5.0.0
- pandas
- numpy
- ipywidgets

### Performance

- Each frame load: < 100ms
- Visualization rendering: < 500ms
- Supports datasets with 1000+ files

## Future Enhancements

- Contour plot toggle
- Export delta data to CSV
- Thumbnail grid for quick navigation
- Zoom/pan synchronization between panels
- Bookmarking specific frame pairs
- Animation playback mode
- Temperature gradient analysis

## License

This project is for thermal data analysis from the Omron D6T-32L-01A sensor.

## Support

For issues or questions, refer to the D6T-32L-01A sensor documentation or check the data format specifications.
