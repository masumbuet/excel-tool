"""
File validation utilities for the Excel processing tool.
"""

import os
from pathlib import Path
from typing import List, Optional
from ..exceptions import FileError


class FileValidator:
    """Utility class for file validation operations."""
    
    @staticmethod
    def validate_input_file(file_path: str) -> Path:
        """
        Validate that the input file exists and is readable.
        
        Args:
            file_path (str): Path to the input file
            
        Returns:
            Path: Validated file path
            
        Raises:
            FileError: If file doesn't exist or isn't readable
        """
        path = Path(file_path)
        
        if not path.exists():
            raise FileError(f"Input file does not exist: {file_path}")
        
        if not path.is_file():
            raise FileError(f"Input path is not a file: {file_path}")
        
        if not os.access(path, os.R_OK):
            raise FileError(f"Input file is not readable: {file_path}")
        
        # Check if it's an Excel file
        valid_extensions = {'.xlsx', '.xls', '.xlsm'}
        if path.suffix.lower() not in valid_extensions:
            raise FileError(f"Input file must be an Excel file (.xlsx, .xls, .xlsm): {file_path}")
        
        return path
    
    @staticmethod
    def validate_output_path(file_path: str) -> Path:
        """
        Validate that the output path is writable.
        
        Args:
            file_path (str): Path to the output file
            
        Returns:
            Path: Validated output path
            
        Raises:
            FileError: If output directory doesn't exist or isn't writable
        """
        path = Path(file_path)
        
        # Create parent directory if it doesn't exist
        path.parent.mkdir(parents=True, exist_ok=True)
        
        # Check if parent directory is writable
        if not os.access(path.parent, os.W_OK):
            raise FileError(f"Output directory is not writable: {path.parent}")
        
        # Ensure output file has .xlsx extension
        if path.suffix.lower() != '.xlsx':
            path = path.with_suffix('.xlsx')
        
        return path