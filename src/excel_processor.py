"""
Core Excel processing module.
Handles reading, filtering, sorting, and writing Excel files.
"""

import pandas as pd
from typing import Dict, List, Any, Optional
from pathlib import Path

from .exceptions import FileError, ColumnError, ProcessingError
from .utils.logger import Logger
from .utils.file_validator import FileValidator
from .utils.data_validator import DataValidator


class ExcelProcessor:
    """Main class for processing Excel files."""
    
    def __init__(self, config: Dict[str, Any]):
        """
        Initialize the Excel processor with configuration.
        
        Args:
            config (Dict[str, Any]): Configuration dictionary
        """
        self.config = config
        self.logger = Logger()
        self.data = None
        
        # Extract configuration values
        self.input_file = config["input_file"]
        self.output_file = config["output_file"]
        self.columns = config["columns"]
        self.sorting_columns = config.get("sorting_columns", [])
        self.sheet_name = config.get("sheet_name")
    
    def process(self):
        """
        Main processing method that orchestrates the entire workflow.
        
        Raises:
            FileError: If file operations fail
            ColumnError: If column operations fail
            ProcessingError: If data processing fails
        """
        try:
            self.logger.info("Starting Excel processing...")
            
            # Step 1: Validate files
            self._validate_files()
            
            # Step 2: Read Excel file
            self._read_excel_file()
            
            # Step 3: Validate and filter columns
            self._filter_columns()
            
            # Step 4: Sort data if sorting columns are specified
            if self.sorting_columns:
                self._sort_data()
            
            # Step 5: Write output file
            self._write_excel_file()
            
            self.logger.info("Excel processing completed successfully!")
            
        except Exception as e:
            self.logger.error(f"Error during Excel processing: {e}")
            raise
    
    def _validate_files(self):
        """Validate input and output file paths."""
        self.logger.info("Validating file paths...")
        
        # Validate input file
        self.input_path = FileValidator.validate_input_file(self.input_file)
        self.logger.info(f"Input file validated: {self.input_path}")
        
        # Validate output path
        self.output_path = FileValidator.validate_output_path(self.output_file)
        self.logger.info(f"Output path validated: {self.output_path}")
    
    def _read_excel_file(self):
        """
        Read the Excel file into a pandas DataFrame.
        
        Raises:
            FileError: If reading the Excel file fails
        """
        try:
            self.logger.info(f"Reading Excel file: {self.input_path}")
            
            # Read Excel file
            if self.sheet_name:
                self.data = pd.read_excel(self.input_path, sheet_name=self.sheet_name)
                self.logger.info(f"Loaded sheet: {self.sheet_name}")
            else:
                self.data = pd.read_excel(self.input_path)
                self.logger.info("Loaded first sheet (default)")
            
            self.logger.info(f"Data loaded successfully. Shape: {self.data.shape}")
            
            # Validate that data is not empty
            DataValidator.validate_data_not_empty(self.data)
            
        except FileNotFoundError:
            raise FileError(f"Excel file not found: {self.input_path}")
        except ValueError as e:
            if "Worksheet" in str(e):
                raise FileError(f"Worksheet '{self.sheet_name}' not found in {self.input_path}")
            else:
                raise FileError(f"Error reading Excel file: {e}")
        except Exception as e:
            raise FileError(f"Unexpected error reading Excel file: {e}")
    
    def _filter_columns(self):
        """
        Filter the DataFrame to include only the specified columns.
        
        Raises:
            ColumnError: If specified columns don't exist in the data
        """
        try:
            self.logger.info("Filtering columns...")
            
            # Get available columns
            available_columns = self.data.columns.tolist()
            self.logger.info(f"Available columns: {available_columns}")
            
            # Validate that all requested columns exist
            DataValidator.validate_columns_exist(self.data, self.columns)
            
            # Filter DataFrame to include only specified columns
            self.data = self.data[self.columns]
            self.logger.info(f"Data filtered to columns: {self.columns}")
            self.logger.info(f"Filtered data shape: {self.data.shape}")
            
        except ColumnError:
            raise
        except Exception as e:
            raise ColumnError(f"Error filtering columns: {e}")
    
    def _sort_data(self):
        """
        Sort the DataFrame based on the specified sorting columns.
        
        Raises:
            ColumnError: If sorting columns don't exist in the filtered data
        """
        try:
            self.logger.info("Sorting data...")
            
            # Validate sorting columns
            DataValidator.validate_sorting_columns(self.data, self.sorting_columns)
            
            # Sort the DataFrame
            self.data = self.data.sort_values(by=self.sorting_columns, na_position='last')
            self.data = self.data.reset_index(drop=True)
            
            self.logger.info(f"Data sorted by columns: {self.sorting_columns}")
            
        except ColumnError:
            raise
        except Exception as e:
            raise ProcessingError(f"Error sorting data: {e}")
    
    def _write_excel_file(self):
        """
        Write the processed DataFrame to an Excel file.
        
        Raises:
            FileError: If writing the Excel file fails
        """
        try:
            self.logger.info(f"Writing output file: {self.output_path}")
            
            # Create output directory if it doesn't exist
            self.output_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Write to Excel file
            self.data.to_excel(self.output_path, index=False, engine='openpyxl')
            
            self.logger.info(f"Output file written successfully: {self.output_path}")
            self.logger.info(f"Output data shape: {self.data.shape}")
            
        except PermissionError:
            raise FileError(f"Permission denied writing to: {self.output_path}")
        except Exception as e:
            raise FileError(f"Error writing Excel file: {e}")
    
    def get_data_info(self) -> Dict[str, Any]:
        """
        Get information about the processed data.
        
        Returns:
            Dict[str, Any]: Information about the processed data
        """
        if self.data is None:
            return {"error": "No data loaded"}
        
        return {
            "shape": self.data.shape,
            "columns": self.data.columns.tolist(),
            "data_types": self.data.dtypes.to_dict(),
            "memory_usage": self.data.memory_usage(deep=True).sum()
        }