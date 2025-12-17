"""
Survey Manager Module
Handles survey creation, management, and statistics
"""

from typing import Dict, List, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class SurveyManager:
    """Manages survey operations"""
    
    def __init__(self, database):
        """Initialize survey manager"""
        self.db = database
    
    def create_survey(self, name: str, description: str, region: str, 
                     start_date: str, end_date: str) -> int:
        """Create a new survey"""
        try:
            survey_id = self.db.insert_survey(
                name=name,
                description=description,
                region=region,
                start_date=start_date,
                end_date=end_date
            )
            logger.info(f"Survey created: {name} (ID: {survey_id})")
            return survey_id
        except Exception as e:
            logger.error(f"Error creating survey: {str(e)}")
            raise
    
    def get_survey(self, survey_id: int) -> Optional[Dict]:
        """Get survey details by ID"""
        return self.db.get_survey_by_id(survey_id)
    
    def list_all_surveys(self) -> List[Dict]:
        """List all surveys"""
        return self.db.get_all_surveys()
    
    def get_statistics(self, survey_id: int) -> Dict:
        """Get comprehensive statistics for a survey"""
        survey = self.get_survey(survey_id)
        if not survey:
            raise ValueError(f"Survey {survey_id} not found")
        
        responses = self.db.get_survey_responses(survey_id)
        response_count = len(responses)
        
        stats = {
            "survey_id": survey_id,
            "survey_name": survey['name'],
            "region": survey['region'],
            "status": survey['status'],
            "total_responses": response_count,
            "start_date": survey['start_date'],
            "end_date": survey['end_date'],
            "created_at": survey['created_at']
        }
        
        # Calculate additional metrics if responses exist
        if response_count > 0:
            stats['completion_rate'] = self._calculate_completion_rate(responses)
            stats['avg_response_time'] = self._calculate_avg_response_time(responses)
            stats['response_breakdown'] = self._get_response_breakdown(responses)
        
        return stats
    
    def _calculate_completion_rate(self, responses: List[Dict]) -> float:
        """Calculate survey completion rate"""
        if not responses:
            return 0.0
        
        # Simplified calculation - can be enhanced based on business logic
        completed = len([r for r in responses if r.get('response_data')])
        return (completed / len(responses)) * 100
    
    def _calculate_avg_response_time(self, responses: List[Dict]) -> str:
        """Calculate average response submission time"""
        if not responses:
            return "N/A"
        
        # This is a simplified version
        return "Real-time collection"
    
    def _get_response_breakdown(self, responses: List[Dict]) -> Dict:
        """Get breakdown of responses by different criteria"""
        breakdown = {
            "by_date": {},
            "unique_respondents": len(set(r['respondent_id'] for r in responses))
        }
        
        # Count responses by submission date
        for response in responses:
            date = response['submitted_at'].split(' ')[0]
            breakdown['by_date'][date] = breakdown['by_date'].get(date, 0) + 1
        
        return breakdown
    
    def update_status(self, survey_id: int, status: str):
        """Update survey status (active, closed, draft)"""
        valid_statuses = ['active', 'closed', 'draft', 'archived']
        if status not in valid_statuses:
            raise ValueError(f"Invalid status. Must be one of {valid_statuses}")
        
        self.db.update_survey_status(survey_id, status)
        logger.info(f"Survey {survey_id} status updated to {status}")
    
    def close_survey(self, survey_id: int):
        """Close a survey"""
        self.update_status(survey_id, 'closed')
    
    def get_active_surveys(self) -> List[Dict]:
        """Get all active surveys"""
        all_surveys = self.list_all_surveys()
        return [s for s in all_surveys if s['status'] == 'active']
