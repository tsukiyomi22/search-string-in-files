# Search String in Files
==========================

A command-line utility to search for strings or patterns in files recursively.

## Features

* Searches for strings/patterns in files and directories recursively
* Supports Unix-style globbing (e.g., `*.txt`)
* Ignores hidden files and directories by default
* Output includes file paths, line numbers, and search results
* Configurable case sensitivity and ignore settings

## Installation

Run the following command to install dependencies:

```bash
pip install -r requirements.txt
```

## Usage Examples

To search for a string in all `.txt` files in the current directory:
```bash
$ python search_string.py --search "hello world" *.txt
```
To ignore case and include hidden files:
```bash
$ python search_string.py --ignore-case --include-hidden hello world
```

## Usage

Run `search_string.py --help` for more information on available options.

Example usage:

```python
import argparse
import os

parser = argparse.ArgumentParser()
parser.add_argument('--search', type=str, required=True)
parser.add_argument('--ignore-case', action='store_true')
parser.add_argument('--include-hidden', action='store_true')
args = parser.parse_args()

# Search logic goes here
```

## Project Structure

* `main.py`: CLI entry point
* `utils.py`: Utility functions (e.g., globbing, file handling)
* `requirements.txt`: Dependencies for installation