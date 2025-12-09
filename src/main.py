#!/usr/bin/env python3
"""
EcoSpace Laboratory - Main Application
Version: 2.3.1
Last modified: 2024-11-15

Main entry point for the environmental monitoring system.
Contains sensor integration, data collection, and reporting modules.
"""

import sys
import logging
from datetime import datetime

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def main():
    """Main application entry point."""
    logger.info("EcoSpace Lab initialized at %s", datetime.now().isoformat())
    
    # Load configuration
    from core.config import load_config
    config = load_config()
    
    # Initialize sensors
    from sensors import SensorArray
    sensors = SensorArray(config)
    
    # Start monitoring
    logger.info("Starting environmental monitoring...")
    sensors.run()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        logger.info("Shutdown signal received.")
        sys.exit(0)
