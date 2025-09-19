"""
Data validation utilities for the Excel processing tool.
"""

import pandas as pd
from typing import List, Dict, Any, Optional
from ..exceptions import ColumnError, ProcessingError


class DataValidator:
    """Utility class for data validation operations."""
    
    @staticmethod
    def validate_columns_exist(dataframe: pd.DataFrame, required_columns: List[str]) -> List[str]:
        """
        Validate that all required columns exist in the DataFrame.
        
        Args:
            dataframe (pd.DataFrame): DataFrame to check
            required_columns (List[str]): List of required column names
            
        Returns:
            List[str]: List of missing columns (empty if all exist)
            
        Raises:
            ColumnError: If any required columns are missing
        """
        available_columns = dataframe.columns.tolist()
        missing_columns = [col for col in required_columns if col not in available_columns]
        
        if missing_columns:
            raise ColumnError(
                f"Required columns not found: {missing_columns}. "
                f"Available columns: {available_columns}"
            )
        
        return missing_columns
    
    @staticmethod
    def validate_data_not_empty(dataframe: pd.DataFrame) -> bool:
        """
        Validate that the DataFrame is not empty.
        
        Args:
            dataframe (pd.DataFrame): DataFrame to check
            
        Returns:
            bool: True if data is valid
            
        Raises:
            ProcessingError: If DataFrame is empty
        """
        if dataframe.empty:
            raise ProcessingError("Input data is empty")
        
        if len(dataframe.columns) == 0:
            raise ProcessingError("Input data has no columns")
        
        return True
    
    @staticmethod
    def get_column_info(dataframe: pd.DataFrame) -> Dict[str, Dict[str, Any]]:
        """
        Get detailed information about DataFrame columns.
        
        Args:
            dataframe (pd.DataFrame): DataFrame to analyze
            
        Returns:
            Dict[str, Dict[str, Any]]: Column information including data types,
                                     null counts, and unique values
        """
        column_info = {}
        
        for column in dataframe.columns:
            column_info[column] = {
                'data_type': str(dataframe[column].dtype),
                'null_count': dataframe[column].isnull().sum(),
                'non_null_count': dataframe[column].notnull().sum(),
                'unique_count': dataframe[column].nunique(),
                'memory_usage': dataframe[column].memory_usage(deep=True)
            }
            
            # Add sample values for non-numeric columns
            if not pd.api.types.is_numeric_dtype(dataframe[column]):
                unique_values = dataframe[column].unique()
                column_info[column]['sample_values'] = unique_values[:5].tolist()
        
        return column_info
    
    @staticmethod
    def validate_sorting_columns(dataframe: pd.DataFrame, sorting_columns: List[str]) -> bool:
        """
        Validate that sorting columns exist and are suitable for sorting.
        
        Args:
            dataframe (pd.DataFrame): DataFrame to check
            sorting_columns (List[str]): List of columns to sort by
            
        Returns:
            bool: True if sorting columns are valid
            
        Raises:
            ColumnError: If sorting columns are invalid
        """
        if not sorting_columns:
            return True
        
        # Check if sorting columns exist
        DataValidator.validate_columns_exist(dataframe, sorting_columns)
        
        # Check for columns that might cause sorting issues
        problematic_columns = []
        for col in sorting_columns:
            # Check if column has all null values
            if dataframe[col].isnull().all():
                problematic_columns.append(f"{col} (all null values)")
        
        if problematic_columns:
            raise ColumnError(
                f"Sorting columns have issues: {problematic_columns}"
            )
        
        return True