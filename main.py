"""
FAO Survey Monitoring System
Main application entry point for monitoring agricultural surveys
"""

import sys
from datetime import datetime
from pathlib import Path
from typing import Optional
import logging

from database import Database
from survey_manager import SurveyManager
from dashboard import Dashboard
from data_collector import DataCollector

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('fao_monitoring.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)


class FAOMonitoringSystem:
    """Main class for FAO Survey Monitoring System"""
    
    def __init__(self, db_path: str = "fao_surveys.db"):
        """Initialize the monitoring system"""
        self.db = Database(db_path)
        self.survey_manager = SurveyManager(self.db)
        self.data_collector = DataCollector(self.db)
        self.dashboard = Dashboard(self.db)
        logger.info("FAO Monitoring System initialized")
    
    def create_survey(self, name: str, description: str, region: str, 
                     start_date: str, end_date: str) -> int:
        """Create a new survey"""
        survey_id = self.survey_manager.create_survey(
            name, description, region, start_date, end_date
        )
        logger.info(f"Created survey: {name} (ID: {survey_id})")
        return survey_id
    
    def add_survey_response(self, survey_id: int, respondent_id: str, 
                           data: dict) -> bool:
        """Add a response to a survey"""
        success = self.data_collector.add_response(survey_id, respondent_id, data)
        if success:
            logger.info(f"Added response for survey {survey_id} from {respondent_id}")
        return success
    
    def get_survey_statistics(self, survey_id: int) -> dict:
        """Get statistics for a specific survey"""
        stats = self.survey_manager.get_statistics(survey_id)
        return stats
    
    def show_dashboard(self):
        """Display the monitoring dashboard"""
        self.dashboard.show()
    
    def export_survey_data(self, survey_id: int, output_file: str):
        """Export survey data to CSV"""
        self.data_collector.export_to_csv(survey_id, output_file)
        logger.info(f"Exported survey {survey_id} data to {output_file}")
    
    def close(self):
        """Close database connections"""
        self.db.close()
        logger.info("FAO Monitoring System closed")


def main():
    """Main function to demonstrate the system"""
    print("=" * 60)
    print("FAO Survey Monitoring System")
    print("=" * 60)
    print()
    
    # Initialize the system
    system = FAOMonitoringSystem()
    
    try:
        # Create a sample survey
        survey_id = system.create_survey(
            name="Agricultural Production Survey 2025",
            description="Annual survey on crop production and livestock",
            region="East Africa",
            start_date="2025-01-01",
            end_date="2025-12-31"
        )
        
        print(f"✓ Created survey with ID: {survey_id}")
        
        # Add sample responses
        sample_responses = [
            {
                "respondent_id": "FARM001",
                "data": {
                    "farm_size": 25.5,
                    "crop_type": "Maize",
                    "yield_tons": 45.2,
                    "livestock_count": 15,
                    "irrigation": "Yes"
                }
            },
            {
                "respondent_id": "FARM002",
                "data": {
                    "farm_size": 18.3,
                    "crop_type": "Coffee",
                    "yield_tons": 12.8,
                    "livestock_count": 8,
                    "irrigation": "No"
                }
            },
            {
                "respondent_id": "FARM003",
                "data": {
                    "farm_size": 42.0,
                    "crop_type": "Tea",
                    "yield_tons": 68.5,
                    "livestock_count": 22,
                    "irrigation": "Yes"
                }
            }
        ]
        
        for response in sample_responses:
            system.add_survey_response(
                survey_id, 
                response["respondent_id"], 
                response["data"]
            )
        
        print(f"✓ Added {len(sample_responses)} sample responses")
        
        # Get and display statistics
        stats = system.get_survey_statistics(survey_id)
        print("\n" + "=" * 60)
        print("SURVEY STATISTICS")
        print("=" * 60)
        for key, value in stats.items():
            print(f"{key}: {value}")
        
        # Export data
        output_file = "survey_export.csv"
        system.export_survey_data(survey_id, output_file)
        print(f"\n✓ Data exported to {output_file}")
        
        # Show dashboard
        print("\n" + "=" * 60)
        print("Generating Dashboard...")
        print("=" * 60)
        system.show_dashboard()
        
    except Exception as e:
        logger.error(f"Error in main: {str(e)}")
        print(f"✗ Error: {str(e)}")
    finally:
        system.close()


if __name__ == "__main__":
    main()
