# IntiPip ????

IntiPip is a Python wrapper for pip that adds a chaotic twist. You can use all standard pip commands, or install random packages just for fun.

## Features
- Standard pip commands: install, uninstall, list, show, freeze, search, debug, help.
- --random [N] installs N random packages from PyPi.
- search <prefix> filters out packages you already have installed.
- Fully compatible with existing pip repositories.

## Installation
Clone the repository and run as a package:

```bash
git clone https://github.com/yourusername/intipip.git
cd intipip
python -m intipip --help
```

Optional global setup:

```bash
sudo python -m pip install .
```

## Usage
```bash
# Normal pip install
python -m intipip install requests

# Install 3 random packages
python -m intipip --random 3

# Search for packages starting with 'flask'
python -m intipip search flask
```
