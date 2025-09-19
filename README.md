# Excel Processing Tool

A modular Python solution for processing Excel files with column filtering and sorting capabilities. This tool reads Excel files, extracts specified columns, applies optional sorting, and generates output Excel files based on configuration settings.

## Features

- **Modular Design**: Clean separation of concerns with dedicated modules for configuration, processing, validation, and utilities
- **Configurable Processing**: All settings managed through a simple JSON configuration file
- **Column Selection**: Extract only the columns you need from input Excel files
- **Multi-level Sorting**: Sort data by multiple columns with priority-based ordering
- **Robust Error Handling**: Comprehensive validation and error reporting
- **File Validation**: Automatic validation of input/output paths and Excel file formats
- **Flexible Sheet Selection**: Process specific sheets or default to the first sheet
- **Logging**: Detailed logging for debugging and monitoring

## Requirements

### Python Installation
This tool is designed to work with your **local Python 3.7 or higher installation** and does **NOT require a virtual environment**. 

**Check your Python installation:**
```bash
python3 --version
```

**Note:** This tool uses your system's Python3 installation directly. No virtual environment setup is needed or recommended.

### Required Python Packages
The following packages must be installed globally on your system using pip3:

```bash
pip3 install pandas openpyxl
```

**Package Details:**
- `pandas` (>=1.3.0): For data manipulation and Excel file processing
- `openpyxl` (>=3.0.0): For reading and writing Excel files (.xlsx, .xlsm)

### Installation Instructions

**Option 1: Install packages individually (macOS/Linux using local Python3):**
```bash
# Install required packages globally
pip3 install pandas openpyxl

# Verify installation
python3 -c "import pandas, openpyxl; print('All packages installed successfully')"
```

**Option 2: Install from requirements.txt file:**
```bash
# Install all required packages from requirements.txt
pip3 install -r requirements.txt

# Verify installation
python3 -c "import pandas, openpyxl; print('All packages installed successfully')"
```

**For Windows (using local Python3):**
```bash
# Install required packages globally  
pip install pandas openpyxl

# Verify installation
python -c "import pandas, openpyxl; print('All packages installed successfully')"
```

**If you encounter permission issues on macOS/Linux:**
```bash
# Install with user flag (still global to your user)
pip3 install --user pandas openpyxl

# Or use sudo (not recommended unless necessary)
sudo pip3 install pandas openpyxl
```

**Important Notes:**
- **No virtual environment needed**: This tool is designed to work with your system's Python3 installation
- **Global installation**: Packages are installed globally and available system-wide
- **Python3 required**: Make sure to use `python3` and `pip3` commands (not `python` or `pip` which might point to Python 2.x)

## Project Structure

```
excel-tool/
├── main.py                 # Main entry point
├── config.json            # Configuration file
├── src/                   # Source code modules
│   ├── __init__.py
│   ├── config_manager.py  # Configuration handling
│   ├── excel_processor.py # Core Excel processing
│   ├── exceptions.py      # Custom exceptions
│   └── utils/            # Utility modules
│       ├── __init__.py
│       ├── logger.py      # Logging utilities
│       ├── file_validator.py  # File validation
│       └── data_validator.py  # Data validation
├── input/                # Input files directory (create as needed)
└── output/               # Output files directory (created automatically)
```

## Configuration

The tool is configured through a `config.json` file in the root directory. Here's the structure:

```json
{
  "input_file": "input/sample_data.xlsx",
  "output_file": "output/processed_data.xlsx",
  "sheet_name": null,
  "columns": [
    "Name",
    "Age",
    "Department",
    "Salary"
  ],
  "sorting_columns": [
    "Department",
    "Salary"
  ]
}
```

### Configuration Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `input_file` | string | Yes | Path to the input Excel file |
| `output_file` | string | Yes | Path for the output Excel file |
| `sheet_name` | string/null | No | Specific sheet to process (null = first sheet) |
| `columns` | array | Yes | List of column names to extract |
| `sorting_columns` | array | No | List of columns to sort by (in priority order) |

### Configuration Details

**input_file**: 
- Must be a valid Excel file (.xlsx, .xls, .xlsm)
- Path can be relative or absolute
- File must exist and be readable

**output_file**:
- Will be created as .xlsx format
- Parent directories will be created automatically
- Path can be relative or absolute

**sheet_name**:
- Set to `null` to use the first sheet
- Set to a string to specify a particular sheet name
- Sheet must exist in the input file

**columns**:
- Must be a non-empty array of strings
- Column names must exist in the input Excel file
- Order in the array determines order in output

**sorting_columns**:
- Optional array for multi-level sorting
- First column has highest priority
- Subsequent columns used for tie-breaking
- All sorting columns must be present in the `columns` array
- Empty array or omitting this field means no sorting

## Usage

### Basic Usage

1. **Prepare your input Excel file** in the designated input directory
2. **Configure** the `config.json` file with your requirements
3. **Run the tool using your local Python3 installation**:

```bash
python3 main.py
```

**Note:** Always use `python3` command to ensure you're using Python 3.x and not Python 2.x

### Step-by-Step Example

1. **Create input directory and add your Excel file:**
```bash
mkdir -p input
# Copy your Excel file to input/sample_data.xlsx
```

2. **Update config.json:**
```json
{
  "input_file": "input/sample_data.xlsx",
  "output_file": "output/filtered_data.xlsx",
  "sheet_name": "Sheet1",
  "columns": ["Employee_ID", "Name", "Department", "Salary"],
  "sorting_columns": ["Department", "Salary"]
}
```

3. **Run the processing:**
```bash
python3 main.py
```

4. **Check the output:**
The processed file will be created at `output/filtered_data.xlsx`

### Advanced Examples

**Extract specific columns without sorting:**
```json
{
  "input_file": "data/employees.xlsx",
  "output_file": "results/employee_names.xlsx",
  "columns": ["First_Name", "Last_Name", "Email"],
  "sorting_columns": []
}
```

**Process a specific sheet with complex sorting:**
```json
{
  "input_file": "reports/quarterly_data.xlsx",
  "output_file": "processed/q1_sorted.xlsx",
  "sheet_name": "Q1_Data",
  "columns": ["Region", "Product", "Sales", "Profit"],
  "sorting_columns": ["Region", "Sales", "Product"]
}
```

## Error Handling

The tool provides comprehensive error handling for common issues:

### Configuration Errors
- Missing or invalid config.json file
- Missing required fields
- Invalid data types in configuration
- Empty or invalid column lists

### File Errors
- Input file not found or not readable
- Invalid Excel file format
- Output directory not writable
- Sheet name not found in Excel file

### Data Errors
- Specified columns not found in Excel data
- Empty input data
- Sorting columns not in selected columns
- Invalid data types for sorting

### Error Messages
All errors are logged with descriptive messages to help identify and resolve issues:

```
2024-01-15 10:30:45 - ExcelTool - ERROR - Excel Tool Error: Columns not found in Excel file: ['InvalidColumn']
2024-01-15 10:30:45 - ExcelTool - ERROR - Available columns: ['Name', 'Age', 'Department', 'Salary']
```

## Logging

The tool provides detailed logging information:

- **INFO**: General processing steps and progress
- **WARNING**: Non-critical issues that don't stop processing
- **ERROR**: Critical errors that stop processing
- **DEBUG**: Detailed information for troubleshooting

Logs are displayed in the console with timestamps and severity levels.

## Troubleshooting

### Common Issues

**"ModuleNotFoundError: No module named 'pandas'"**
```bash
# Install packages globally using pip3
pip3 install pandas openpyxl

# Verify the packages are installed for your Python3
python3 -c "import pandas, openpyxl; print('Success')"
```

**"Input file does not exist"**
- Check the file path in config.json
- Ensure the file exists and is accessible
- Use absolute paths if relative paths cause issues

**"Columns not found in Excel file"**
- Check column names for exact matches (case-sensitive)
- Verify the correct sheet is being processed
- Use Excel to confirm column names in the source file

**"Permission denied writing to output"**
- Ensure output directory is writable
- Close the output Excel file if it's open in another application
- Check file permissions

### Getting Help

1. **Check the logs** for detailed error messages
2. **Verify your config.json** syntax and values
3. **Confirm all required packages** are installed
4. **Test with a simple configuration** first

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit issues, feature requests, or pull requests.