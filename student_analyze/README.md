# Student Analyze

A web-based student data analysis and visualization tool.

## Features

- **Data Import**: Support for Excel files (.xlsx, .xls) with student information
- **Data Analysis**: Comprehensive statistical analysis of student scores
- **Interactive Visualizations**: 
  - Score distribution charts
  - Gender distribution pie charts
  - Score range analysis
  - Subject comparison charts
- **Sample Data Generation**: Built-in tool to create test datasets

## Files

- `student_analyzer.html` - Main application for analyzing student data
- `chart_preview.html` - Standalone chart preview and testing
- `create_sample_data.html` - Tool for generating sample Excel data
- `read_excel.py` - Python script for processing Excel files

## Usage

1. Open `student_analyzer.html` in a web browser
2. Upload an Excel file with student data
3. View the generated analysis and charts
4. Export or save results as needed

## Data Format

The Excel file should contain columns such as:
- Student ID
- Name
- Gender
- Subject scores
- Total score
- Average score

## Technologies

- HTML5/CSS3
- JavaScript
- Chart.js for data visualization
- SheetJS for Excel file processing
- Python for backend processing