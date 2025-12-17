"""
Configuration settings for FAO Survey Monitoring System
"""

import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).resolve().parent

# Database configuration
DATABASE_NAME = "fao_surveys.db"
DATABASE_PATH = os.path.join(BASE_DIR, DATABASE_NAME)

# Logging configuration
LOG_FILE = "fao_monitoring.log"
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# Survey configuration
DEFAULT_SURVEY_STATUS = "active"
VALID_SURVEY_STATUSES = ["active", "closed", "draft", "archived"]

# Data export configuration
DEFAULT_EXPORT_FORMAT = "csv"
SUPPORTED_EXPORT_FORMATS = ["csv", "json", "xlsx"]
EXPORT_DIRECTORY = os.path.join(BASE_DIR, "exports")

# Dashboard configuration
DASHBOARD_TITLE = "FAO Survey Monitoring Dashboard"
DASHBOARD_REFRESH_INTERVAL = 60  # seconds
MAX_RECENT_ACTIVITIES = 10

# Validation rules
MAX_SURVEY_NAME_LENGTH = 200
MAX_DESCRIPTION_LENGTH = 1000
MIN_RESPONDENT_ID_LENGTH = 3
MAX_RESPONDENT_ID_LENGTH = 50

# Regional settings
DEFAULT_REGION = "Global"
SUPPORTED_REGIONS = [
    "Global",
    "Africa",
    "Asia",
    "Europe",
    "North America",
    "South America",
    "Oceania",
    "East Africa",
    "West Africa",
    "Central Africa",
    "Southern Africa",
    "North Africa"
]

# Date format
DATE_FORMAT = "%Y-%m-%d"
DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"

# System settings
DEBUG_MODE = False
AUTO_BACKUP = True
BACKUP_DIRECTORY = os.path.join(BASE_DIR, "backups")
BACKUP_FREQUENCY = 86400  # 24 hours in seconds

# Performance settings
MAX_BATCH_SIZE = 1000
QUERY_TIMEOUT = 30  # seconds
CONNECTION_POOL_SIZE = 5

# Report settings
REPORT_TEMPLATE_DIR = os.path.join(BASE_DIR, "templates")
REPORT_OUTPUT_DIR = os.path.join(BASE_DIR, "reports")

# Create necessary directories
def initialize_directories():
    """Create necessary directories if they don't exist"""
    directories = [
        EXPORT_DIRECTORY,
        BACKUP_DIRECTORY,
        REPORT_TEMPLATE_DIR,
        REPORT_OUTPUT_DIR
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)

# Survey field types
FIELD_TYPES = {
    "text": str,
    "number": (int, float),
    "boolean": bool,
    "date": str,
    "choice": str,
    "multiple_choice": list
}

# Response validation
REQUIRED_RESPONSE_FIELDS = ["respondent_id"]

# API settings (if implementing REST API)
API_VERSION = "v1"
API_BASE_URL = "/api/v1"
API_RATE_LIMIT = 100  # requests per minute

# Security settings
ENABLE_AUTHENTICATION = False
SESSION_TIMEOUT = 3600  # 1 hour in seconds
PASSWORD_MIN_LENGTH = 8

# Notification settings
ENABLE_NOTIFICATIONS = False
NOTIFICATION_EMAIL = "admin@fao-monitoring.org"
SMTP_SERVER = "smtp.example.com"
SMTP_PORT = 587

# Analytics settings
ENABLE_ANALYTICS = True
ANALYTICS_RETENTION_DAYS = 365
ENABLE_REAL_TIME_STATS = True

# System metadata
SYSTEM_NAME = "FAO Survey Monitoring System"
SYSTEM_VERSION = "1.0.0"
SYSTEM_DESCRIPTION = "Comprehensive monitoring system for agricultural surveys"
ORGANIZATION = "Food and Agriculture Organization (FAO)"

# Feature flags
FEATURES = {
    "export_csv": True,
    "export_json": True,
    "export_excel": False,  # Requires openpyxl
    "dashboard_html": True,
    "email_reports": False,
    "api_access": False,
    "data_visualization": False,  # Requires matplotlib
    "advanced_analytics": False   # Requires pandas
}

# Initialize directories on import
initialize_directories()
