# libjpeg 3.0.2 (Major v3)

VFX Platform 2025 compatible build package for libjpeg.

## Package Information

- **Package Name**: libjpeg
- **Version**: 3.0.2
- **Major Version**: 3
- **Repository**: vfxplatform-2025/libjpeg-3
- **Description**: Fast JPEG image codec based on libjpeg

## Build Instructions

```bash
rez-build -i
```

## Package Structure

```
libjpeg/
├── 3.0.2/
│   ├── package.py      # Rez package configuration
│   ├── rezbuild.py     # Build script
│   ├── get_source.sh   # Source download script (if applicable)
│   └── README.md       # This file
```

## Installation

When built with `install` target, installs to: `/core/Linux/APPZ/packages/libjpeg/3.0.2`

## Version Strategy

This repository contains **Major Version 3** of libjpeg. Different major versions are maintained in separate repositories:

- Major v3: `vfxplatform-2025/libjpeg-3`

## VFX Platform 2025

This package is part of the VFX Platform 2025 initiative, ensuring compatibility across the VFX industry standard software stack.
