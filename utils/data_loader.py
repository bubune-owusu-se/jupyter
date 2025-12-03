"""
Data loading utilities for D6T-32L-01A thermal sensor CSV files.
"""

import os
import pandas as pd
import numpy as np
from pathlib import Path
from typing import List, Tuple
from scipy import ndimage
from scipy.interpolate import RectBivariateSpline


def load_csv_as_matrix(filepath: str) -> np.ndarray:
    """
    Load D6T-32L-01A thermal CSV into 32x32 numpy array.

    Args:
        filepath: Path to CSV file with Row, Column, Temperature columns

    Returns:
        32x32 numpy array of temperature values

    Raises:
        AssertionError: If file doesn't contain exactly 1024 readings
        ValueError: If Row or Column values are out of range (0-31)
    """
    df = pd.read_csv(filepath)

    # Validate dimensions
    if len(df) != 1024:
        raise AssertionError(f"Expected 1024 readings, got {len(df)}")

    # Validate column presence
    required_cols = ['Row', 'Column', 'Temperature']
    if not all(col in df.columns for col in required_cols):
        raise ValueError(f"CSV must contain columns: {required_cols}")

    # Validate row and column ranges
    if df['Row'].min() < 0 or df['Row'].max() > 31:
        raise ValueError(f"Row values must be 0-31, got range {df['Row'].min()}-{df['Row'].max()}")
    if df['Column'].min() < 0 or df['Column'].max() > 31:
        raise ValueError(f"Column values must be 0-31, got range {df['Column'].min()}-{df['Column'].max()}")

    # Create empty 32x32 matrix
    matrix = np.zeros((32, 32))

    # Fill matrix using Row and Column indices
    for _, row in df.iterrows():
        matrix[int(row['Row']), int(row['Column'])] = row['Temperature']

    return matrix


def get_csv_files(directory: str, pattern: str = 'thermal_*_raw.csv') -> List[str]:
    """
    Recursively find all CSV files matching the pattern.

    Args:
        directory: Root directory to search
        pattern: Glob pattern for matching files (default: thermal_*_raw.csv)

    Returns:
        Sorted list of absolute file paths
    """
    directory_path = Path(directory)

    if not directory_path.exists():
        raise ValueError(f"Directory does not exist: {directory}")

    if not directory_path.is_dir():
        raise ValueError(f"Path is not a directory: {directory}")

    # Find all matching CSV files recursively
    csv_files = list(directory_path.rglob(pattern))

    # Convert to absolute paths and sort
    csv_files = [str(f.absolute()) for f in csv_files]
    csv_files.sort()

    return csv_files


def calculate_delta(frame_1: np.ndarray, frame_2: np.ndarray) -> np.ndarray:
    """
    Compute difference between two thermal frames.

    Args:
        frame_1: First thermal frame (32x32 array)
        frame_2: Second thermal frame (32x32 array)

    Returns:
        Delta array (frame_2 - frame_1)

    Raises:
        ValueError: If frames have different shapes
    """
    if frame_1.shape != frame_2.shape:
        raise ValueError(f"Frame shapes must match: {frame_1.shape} vs {frame_2.shape}")

    if frame_1.shape != (32, 32):
        raise ValueError(f"Frames must be 32x32, got {frame_1.shape}")

    return frame_2 - frame_1


def validate_dimensions(data: np.ndarray) -> bool:
    """
    Verify data is 32x32 as expected from D6T-32L-01A sensor.

    Args:
        data: Numpy array to validate

    Returns:
        True if valid, False otherwise
    """
    return data.shape == (32, 32)


def extract_timestamp_from_filename(filepath: str) -> str:
    """
    Extract human-readable timestamp from thermal CSV filename.

    Args:
        filepath: Path to CSV file (e.g., thermal_20250605_105951_raw.csv)

    Returns:
        Formatted timestamp string (e.g., "2025-06-05 10:59:51")
    """
    filename = Path(filepath).stem

    # Expected format: thermal_YYYYMMDD_HHMMSS_raw
    parts = filename.split('_')
    if len(parts) >= 3:
        date_part = parts[1]  # YYYYMMDD
        time_part = parts[2]  # HHMMSS

        if len(date_part) == 8 and len(time_part) == 6:
            year = date_part[:4]
            month = date_part[4:6]
            day = date_part[6:8]
            hour = time_part[:2]
            minute = time_part[2:4]
            second = time_part[4:6]

            return f"{year}-{month}-{day} {hour}:{minute}:{second}"

    # Fallback to filename if parsing fails
    return filename


def get_temperature_stats(data: np.ndarray) -> dict:
    """
    Calculate temperature statistics for a thermal frame.

    Args:
        data: 32x32 thermal data array

    Returns:
        Dictionary with min, max, mean, and std statistics
    """
    return {
        'min': np.min(data),
        'max': np.max(data),
        'mean': np.mean(data),
        'std': np.std(data)
    }


def interpolate_thermal_data(data: np.ndarray, scale_factor: int = 4, method: str = 'bicubic') -> np.ndarray:
    """
    Interpolate thermal data to a higher resolution.

    Args:
        data: 32x32 thermal data array
        scale_factor: Upscaling factor (default: 4 for 128x128 output)
        method: Interpolation method ('nearest', 'bilinear', 'bicubic', 'spline')

    Returns:
        Interpolated array of size (32*scale_factor, 32*scale_factor)
    """
    if method == 'nearest':
        # Nearest neighbor interpolation (blocky)
        return ndimage.zoom(data, scale_factor, order=0)

    elif method == 'bilinear':
        # Bilinear interpolation (smooth)
        return ndimage.zoom(data, scale_factor, order=1)

    elif method == 'bicubic':
        # Bicubic interpolation (smoother)
        return ndimage.zoom(data, scale_factor, order=3)

    elif method == 'spline':
        # High-quality spline interpolation
        rows, cols = data.shape
        x = np.arange(rows)
        y = np.arange(cols)

        # Create spline interpolator
        spline = RectBivariateSpline(x, y, data, kx=3, ky=3)

        # Create new grid
        new_rows = rows * scale_factor
        new_cols = cols * scale_factor
        x_new = np.linspace(0, rows - 1, new_rows)
        y_new = np.linspace(0, cols - 1, new_cols)

        # Interpolate
        return spline(x_new, y_new)

    else:
        raise ValueError(f"Unknown interpolation method: {method}. Use 'nearest', 'bilinear', 'bicubic', or 'spline'")
