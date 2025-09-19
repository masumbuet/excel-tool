#!/usr/bin/env python3
"""
Excel Processing Tool - Main Entry Point
This script processes Excel files based on configuration settings.
"""

import sys
import os
from pathlib import Path

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.config_manager import ConfigManager
from src.excel_processor import ExcelProcessor
from src.utils.logger import Logger
from src.exceptions import ExcelToolError


def main():
    """Main function to run the Excel processing tool."""
    logger = Logger()
    
    try:
        # Initialize configuration manager
        config_manager = ConfigManager()
        config = config_manager.load_config()
        
        # Initialize Excel processor
        processor = ExcelProcessor(config)
        
        # Process the Excel file
        processor.process()
        
        logger.info("Excel processing completed successfully!")
        
    except ExcelToolError as e:
        logger.error(f"Excel Tool Error: {e}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()