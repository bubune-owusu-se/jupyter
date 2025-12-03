"""
Test script for data_loader utilities.
Run this after installing dependencies: pip install -r requirements.txt
"""

import sys
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from utils.data_loader import (
    load_csv_as_matrix,
    get_csv_files,
    calculate_delta,
    extract_timestamp_from_filename,
    get_temperature_stats
)

def test_data_loader():
    """Test all data loader functions."""

    # Test data directory
    data_dir = r'C:\Users\bubun\CascadeProjects\Thermal-Monitoring\thermal_data\raw_data'

    print("=" * 60)
    print("Testing D6T-32L-01A Data Loader")
    print("=" * 60)

    # Test 1: Get CSV files
    print("\n[1] Testing get_csv_files...")
    try:
        csv_files = get_csv_files(data_dir)
        print(f"   ✓ Found {len(csv_files)} CSV files")
        if csv_files:
            print(f"   First file: {Path(csv_files[0]).name}")
            print(f"   Last file: {Path(csv_files[-1]).name}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False

    if len(csv_files) < 2:
        print("   ⚠ Need at least 2 files for full testing")
        return False

    # Test 2: Load single CSV
    print("\n[2] Testing load_csv_as_matrix...")
    try:
        matrix = load_csv_as_matrix(csv_files[0])
        print(f"   ✓ Loaded matrix shape: {matrix.shape}")
        print(f"   Temperature range: {matrix.min():.2f}°C to {matrix.max():.2f}°C")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False

    # Test 3: Load two files and calculate delta
    print("\n[3] Testing calculate_delta...")
    try:
        matrix1 = load_csv_as_matrix(csv_files[0])
        matrix2 = load_csv_as_matrix(csv_files[1])
        delta = calculate_delta(matrix1, matrix2)
        print(f"   ✓ Delta calculated successfully")
        print(f"   Delta range: {delta.min():.2f}°C to {delta.max():.2f}°C")
        print(f"   Mean delta: {delta.mean():.2f}°C")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False

    # Test 4: Extract timestamps
    print("\n[4] Testing extract_timestamp_from_filename...")
    try:
        timestamp1 = extract_timestamp_from_filename(csv_files[0])
        timestamp2 = extract_timestamp_from_filename(csv_files[1])
        print(f"   ✓ File 1 timestamp: {timestamp1}")
        print(f"   ✓ File 2 timestamp: {timestamp2}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False

    # Test 5: Get temperature statistics
    print("\n[5] Testing get_temperature_stats...")
    try:
        stats = get_temperature_stats(matrix1)
        print(f"   ✓ Statistics calculated:")
        print(f"      Min:  {stats['min']:.2f}°C")
        print(f"      Max:  {stats['max']:.2f}°C")
        print(f"      Mean: {stats['mean']:.2f}°C")
        print(f"      Std:  {stats['std']:.2f}°C")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False

    print("\n" + "=" * 60)
    print("✅ All tests passed successfully!")
    print("=" * 60)
    return True

if __name__ == "__main__":
    try:
        success = test_data_loader()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n✗ Fatal error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
