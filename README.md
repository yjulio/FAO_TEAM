# FAO Survey Monitoring System

A comprehensive Python-based monitoring system for managing agricultural surveys for the Food and Agriculture Organization (FAO).

## Features

- **Survey Management**: Create, manage, and monitor agricultural surveys
- **Data Collection**: Collect and validate survey responses from respondents
- **Real-time Dashboard**: Monitor survey progress and statistics in real-time
- **Data Export**: Export survey data to CSV and JSON formats
- **Statistics & Analytics**: Generate comprehensive statistics and reports
- **Database Management**: SQLite-based storage for all survey data

## Project Structure

```
fao_survey_monitoring/
├── main.py                 # Main application entry point
├── database.py            # Database management and operations
├── survey_manager.py      # Survey creation and management
├── data_collector.py      # Data collection and export
├── dashboard.py           # Monitoring dashboard and visualization
├── requirements.txt       # Python dependencies
├── config.py             # Configuration settings
└── README.md             # This file
```

## Installation

1. Install Python 3.8 or higher

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Run the main application with sample data:

```bash
python main.py
```

### Creating a Survey

```python
from main import FAOMonitoringSystem

system = FAOMonitoringSystem()

survey_id = system.create_survey(
    name="Agricultural Production Survey 2025",
    description="Annual survey on crop production and livestock",
    region="East Africa",
    start_date="2025-01-01",
    end_date="2025-12-31"
)
```

### Adding Survey Responses

```python
response_data = {
    "farm_size": 25.5,
    "crop_type": "Maize",
    "yield_tons": 45.2,
    "livestock_count": 15,
    "irrigation": "Yes"
}

system.add_survey_response(
    survey_id=1,
    respondent_id="FARM001",
    data=response_data
)
```

### Viewing Statistics

```python
stats = system.get_survey_statistics(survey_id=1)
print(stats)
```

### Exporting Data

```python
# Export to CSV
system.export_survey_data(survey_id=1, output_file="survey_data.csv")

# Export to JSON
data_collector.export_to_json(survey_id=1, output_file="survey_data.json")
```

### Displaying Dashboard

```python
system.show_dashboard()
```

## Key Components

### Database (`database.py`)
- Manages SQLite database operations
- Handles surveys, responses, metrics, and respondents
- Provides query methods for data retrieval

### Survey Manager (`survey_manager.py`)
- Creates and manages surveys
- Calculates survey statistics
- Updates survey status

### Data Collector (`data_collector.py`)
- Collects and validates survey responses
- Exports data to CSV and JSON
- Provides aggregated data analysis

### Dashboard (`dashboard.py`)
- Displays monitoring dashboard
- Generates survey reports
- Exports HTML dashboard for web viewing

## Database Schema

### Surveys Table
- Survey information (name, description, region, dates, status)

### Survey Responses Table
- Individual responses with JSON data storage
- Links to surveys and respondents

### Survey Metrics Table
- Custom metrics and measurements

### Respondents Table
- Respondent information and registration

### Survey Questions Table
- Survey question definitions

## Configuration

Edit `config.py` to customize:
- Database path
- Logging settings
- Export formats
- Regional settings

## Logging

All operations are logged to `fao_monitoring.log` for audit and debugging purposes.

## Examples

See `main.py` for complete examples of:
- Creating surveys
- Adding responses
- Generating statistics
- Exporting data
- Displaying dashboards

## Requirements

- Python 3.8+
- SQLite3 (included with Python)
- See `requirements.txt` for additional dependencies

## Contributing

For contributions or issues, please refer to the project documentation.

## License

This project is designed for FAO survey monitoring purposes.

## Support

For support and questions, please refer to the project documentation or contact the development team.
