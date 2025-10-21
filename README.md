# ECU Map Editor

A desktop application for editing and analyzing Engine Control Unit (ECU) calibration maps and tables.

## Overview

This tool provides a graphical interface for viewing and modifying ECU calibration data, commonly used in automotive tuning and engine management. It includes utilities for both editing known maps and discovering embedded matrices in binary firmware files.

## Features

### ECU Map Editor (GUI)
- **Dark-themed interface** built with PyQt6
- **Organized parameter categories:**
  - **Fuel:** Multi-cylinder fuel maps, AFR targets, injector dead time, fuel cut
  - **Ignition:** Timing maps, throttle-based ignition, rev limiter
  - **Corrections:** Engine temperature and intake air temperature corrections
  - **Other:** Coil dwell time, idle target, throttle response
- **2D calibration tables** with RPM/voltage axes
- **Editable cells** for precise tuning adjustments

### Matrix Finder Utility
- Scans binary ECU firmware files to detect embedded calibration matrices
- Identifies potential 2D tables of various sizes (up to 32x32)
- Reports byte offsets and dimensions for discovered maps
- Helps locate unknown calibration data in firmware dumps

## Requirements

- Python 3.9+
- PyQt6
- NumPy
- IntelHex

## Installation

```bash
# Install dependencies using pip
pip install pyqt6 numpy intelhex

# Or using uv (if available)
uv sync
```

## Usage

### Launch the Map Editor

```bash
python main.py
```

The editor window will open with a tree view of available parameters on the left and editable calibration tables on the right.

### Scan Binary Files for Maps

```bash
python matrix-finder.py
```

Edit the `binary_path` variable in the script to point to your ECU firmware file. The script will output detected matrix positions and sizes.

## Project Structure

- `main.py` - PyQt6 GUI application for editing ECU maps
- `matrix-finder.py` - Binary analysis tool for discovering calibration tables
- `pyproject.toml` - Project dependencies and metadata

## Development

This project uses modern Python tooling:
- **uv** for dependency management
- **PyQt6** for the GUI framework
- **NumPy** for efficient matrix operations

## License

[Specify your license here]

## Contributing

Contributions welcome! Please ensure any new maps or parameters added follow the existing structure and naming conventions.

## Disclaimer

**Warning:** Modifying ECU calibration data can damage your engine or void warranties. Always make backups of original firmware and test changes carefully. Use at your own risk.
