"""
Data Collection Module
Handles survey response collection and data export
"""

import csv
import json
from typing import Dict, List, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class DataCollector:
    """Handles data collection and export operations"""
    
    def __init__(self, database):
        """Initialize data collector"""
        self.db = database
    
    def add_response(self, survey_id: int, respondent_id: str, 
                    data: dict, location: str = None) -> bool:
        """Add a survey response"""
        try:
            # Validate survey exists
            survey = self.db.get_survey_by_id(survey_id)
            if not survey:
                logger.error(f"Survey {survey_id} not found")
                return False
            
            # Check if survey is active
            if survey['status'] != 'active':
                logger.warning(f"Survey {survey_id} is not active")
                return False
            
            # Insert response
            response_id = self.db.insert_response(
                survey_id=survey_id,
                respondent_id=respondent_id,
                response_data=data,
                location=location
            )
            
            logger.info(f"Response added: ID {response_id} for survey {survey_id}")
            return True
            
        except Exception as e:
            logger.error(f"Error adding response: {str(e)}")
            return False
    
    def get_responses(self, survey_id: int) -> List[Dict]:
        """Get all responses for a survey"""
        return self.db.get_survey_responses(survey_id)
    
    def get_response_by_id(self, response_id: int) -> Optional[Dict]:
        """Get a specific response by ID"""
        query = "SELECT * FROM survey_responses WHERE id = ?"
        response = self.db.fetch_one(query, (response_id,))
        if response:
            response['response_data'] = json.loads(response['response_data'])
        return response
    
    def export_to_csv(self, survey_id: int, output_file: str):
        """Export survey responses to CSV file"""
        try:
            responses = self.get_responses(survey_id)
            
            if not responses:
                logger.warning(f"No responses found for survey {survey_id}")
                return
            
            # Get all unique field names from responses
            all_fields = set()
            for response in responses:
                all_fields.update(response['response_data'].keys())
            
            # Prepare CSV headers
            headers = ['response_id', 'survey_id', 'respondent_id', 'submitted_at', 'location']
            headers.extend(sorted(all_fields))
            
            # Write to CSV
            with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=headers)
                writer.writeheader()
                
                for response in responses:
                    row = {
                        'response_id': response['id'],
                        'survey_id': response['survey_id'],
                        'respondent_id': response['respondent_id'],
                        'submitted_at': response['submitted_at'],
                        'location': response.get('location', '')
                    }
                    # Add response data fields
                    row.update(response['response_data'])
                    writer.writerow(row)
            
            logger.info(f"Exported {len(responses)} responses to {output_file}")
            
        except Exception as e:
            logger.error(f"Error exporting to CSV: {str(e)}")
            raise
    
    def export_to_json(self, survey_id: int, output_file: str):
        """Export survey responses to JSON file"""
        try:
            responses = self.get_responses(survey_id)
            survey = self.db.get_survey_by_id(survey_id)
            
            export_data = {
                'survey': survey,
                'total_responses': len(responses),
                'exported_at': datetime.now().isoformat(),
                'responses': responses
            }
            
            with open(output_file, 'w', encoding='utf-8') as jsonfile:
                json.dump(export_data, jsonfile, indent=2, ensure_ascii=False)
            
            logger.info(f"Exported survey data to {output_file}")
            
        except Exception as e:
            logger.error(f"Error exporting to JSON: {str(e)}")
            raise
    
    def validate_response(self, survey_id: int, response_data: dict) -> tuple[bool, List[str]]:
        """Validate response data against survey requirements"""
        errors = []
        
        # Check if survey exists
        survey = self.db.get_survey_by_id(survey_id)
        if not survey:
            errors.append(f"Survey {survey_id} not found")
            return False, errors
        
        # Check if survey is active
        if survey['status'] != 'active':
            errors.append("Survey is not active")
        
        # Check for required fields (can be enhanced with actual survey schema)
        required_fields = ['respondent_id']
        for field in required_fields:
            if field not in response_data:
                errors.append(f"Missing required field: {field}")
        
        # Validate data types and formats
        if not response_data:
            errors.append("Response data is empty")
        
        is_valid = len(errors) == 0
        return is_valid, errors
    
    def get_aggregated_data(self, survey_id: int) -> Dict:
        """Get aggregated statistics from response data"""
        responses = self.get_responses(survey_id)
        
        if not responses:
            return {}
        
        aggregated = {
            'total_responses': len(responses),
            'field_statistics': {}
        }
        
        # Collect all numeric fields and calculate statistics
        all_fields = {}
        for response in responses:
            for key, value in response['response_data'].items():
                if key not in all_fields:
                    all_fields[key] = []
                all_fields[key].append(value)
        
        # Calculate statistics for numeric fields
        for field, values in all_fields.items():
            numeric_values = [v for v in values if isinstance(v, (int, float))]
            if numeric_values:
                aggregated['field_statistics'][field] = {
                    'min': min(numeric_values),
                    'max': max(numeric_values),
                    'avg': sum(numeric_values) / len(numeric_values),
                    'count': len(numeric_values)
                }
            else:
                # For non-numeric fields, count occurrences
                unique_values = set(str(v) for v in values)
                aggregated['field_statistics'][field] = {
                    'unique_count': len(unique_values),
                    'total_count': len(values)
                }
        
        return aggregated
