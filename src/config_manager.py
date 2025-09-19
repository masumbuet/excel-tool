"""
Configuration manager for the Excel processing tool.
Handles loading and validating configuration from config.json.
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Any, Optional
from .exceptions import ConfigError
from .utils.logger import Logger


class ConfigManager:
    """Manages configuration loading and validation."""
    
    def __init__(self, config_path: str = "config.json"):
        """
        Initialize the configuration manager.
        
        Args:
            config_path (str): Path to the configuration file
        """
        self.config_path = Path(config_path)
        self.logger = Logger()
        self._config = None
    
    def load_config(self) -> Dict[str, Any]:
        """
        Load and validate configuration from the config file.
        
        Returns:
            Dict[str, Any]: Validated configuration dictionary
            
        Raises:
            ConfigError: If configuration is invalid or missing
        """
        if not self.config_path.exists():
            raise ConfigError(f"Configuration file not found: {self.config_path}")
        
        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                self._config = json.load(f)
        except json.JSONDecodeError as e:
            raise ConfigError(f"Invalid JSON in configuration file: {e}")
        except Exception as e:
            raise ConfigError(f"Error reading configuration file: {e}")
        
        self._validate_config()
        self.logger.info(f"Configuration loaded from: {self.config_path}")
        return self._config
    
    def _validate_config(self):
        """
        Validate the loaded configuration.
        
        Raises:
            ConfigError: If configuration is invalid
        """
        required_fields = ["input_file", "output_file", "columns"]
        
        for field in required_fields:
            if field not in self._config:
                raise ConfigError(f"Missing required configuration field: {field}")
        
        # Validate input_file
        if not isinstance(self._config["input_file"], str) or not self._config["input_file"].strip():
            raise ConfigError("input_file must be a non-empty string")
        
        # Validate output_file
        if not isinstance(self._config["output_file"], str) or not self._config["output_file"].strip():
            raise ConfigError("output_file must be a non-empty string")
        
        # Validate columns
        columns = self._config["columns"]
        if not isinstance(columns, list):
            raise ConfigError("columns must be a list")
        
        if len(columns) == 0:
            raise ConfigError("columns list cannot be empty")
        
        for i, col in enumerate(columns):
            if not isinstance(col, str) or not col.strip():
                raise ConfigError(f"Column at index {i} must be a non-empty string")
        
        # Validate optional sorting_columns
        if "sorting_columns" in self._config:
            sorting_columns = self._config["sorting_columns"]
            if not isinstance(sorting_columns, list):
                raise ConfigError("sorting_columns must be a list")
            
            for i, col in enumerate(sorting_columns):
                if not isinstance(col, str) or not col.strip():
                    raise ConfigError(f"Sorting column at index {i} must be a non-empty string")
        else:
            # Set default empty list if not provided
            self._config["sorting_columns"] = []
        
        # Validate optional sheet_name
        if "sheet_name" in self._config:
            sheet_name = self._config["sheet_name"]
            if sheet_name is not None and not isinstance(sheet_name, str):
                raise ConfigError("sheet_name must be a string or null")
        else:
            # Set default to None (will use first sheet)
            self._config["sheet_name"] = None
    
    def get_input_file(self) -> str:
        """Get the input file path from configuration."""
        return self._config["input_file"]
    
    def get_output_file(self) -> str:
        """Get the output file path from configuration."""
        return self._config["output_file"]
    
    def get_columns(self) -> List[str]:
        """Get the list of columns to extract."""
        return self._config["columns"]
    
    def get_sorting_columns(self) -> List[str]:
        """Get the list of columns to sort by."""
        return self._config["sorting_columns"]
    
    def get_sheet_name(self) -> Optional[str]:
        """Get the sheet name to process."""
        return self._config["sheet_name"]