#!/usr/bin/env python3
"""
Configuration loader for EcoSpace Lab
Reads config files and environment variables
"""

import json
import os
from pathlib import Path

def load_config():
    """Load configuration from multiple sources."""
    config = {}
    
    # Load from config.json if exists
    config_file = Path(__file__).parent.parent.parent / "config.json"
    if config_file.exists():
        with open(config_file) as f:
            config.update(json.load(f))
    
    # Override with environment variables
    config['debug'] = os.getenv('DEBUG_MODE', 'false').lower() == 'true'
    config['log_level'] = os.getenv('LOG_LEVEL', 'INFO')
    
    return config
