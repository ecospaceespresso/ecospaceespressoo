#!/bin/bash
# Build script for EcoSpace Lab
# Version: 2.1.0

set -e

echo "Building EcoSpace Laboratory..."

# Check dependencies
python3 --version
pip3 --version

# Install requirements
pip3 install -q -r requirements.txt

# Run tests
echo "Running test suite..."
pytest tests/ -v

# Build documentation
echo "Building docs..."
sphinx-build -b html docs/ build/docs/

# Create distribution
echo "Creating distribution..."
python3 setup.py sdist bdist_wheel

echo "Build complete!"
# CTF{not_this_branch}
