"""
Dashboard Module
Provides monitoring dashboard and data visualization
"""

from typing import Dict, List
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class Dashboard:
    """Dashboard for monitoring surveys and visualizing data"""
    
    def __init__(self, database):
        """Initialize dashboard"""
        self.db = database
    
    def show(self):
        """Display the main dashboard"""
        print("\n" + "=" * 80)
        print(" " * 25 + "FAO SURVEY MONITORING DASHBOARD")
        print("=" * 80)
        
        # Get all surveys
        surveys = self.db.get_all_surveys()
        
        if not surveys:
            print("\nNo surveys found in the system.")
            return
        
        # Display summary statistics
        self._display_summary(surveys)
        
        # Display individual survey details
        self._display_survey_list(surveys)
        
        # Display recent activity
        self._display_recent_activity()
        
        print("=" * 80)
    
    def _display_summary(self, surveys: List[Dict]):
        """Display summary statistics"""
        total_surveys = len(surveys)
        active_surveys = sum(1 for s in surveys if s['status'] == 'active')
        closed_surveys = sum(1 for s in surveys if s['status'] == 'closed')
        
        # Calculate total responses
        total_responses = 0
        for survey in surveys:
            total_responses += self.db.get_response_count(survey['id'])
        
        print("\n📊 SYSTEM OVERVIEW")
        print("-" * 80)
        print(f"Total Surveys:        {total_surveys}")
        print(f"Active Surveys:       {active_surveys}")
        print(f"Closed Surveys:       {closed_surveys}")
        print(f"Total Responses:      {total_responses}")
        print(f"Average per Survey:   {total_responses / total_surveys if total_surveys > 0 else 0:.1f}")
    
    def _display_survey_list(self, surveys: List[Dict]):
        """Display list of surveys with their statistics"""
        print("\n📋 SURVEY LIST")
        print("-" * 80)
        print(f"{'ID':<5} {'Name':<35} {'Region':<15} {'Status':<10} {'Responses':<10}")
        print("-" * 80)
        
        for survey in surveys:
            response_count = self.db.get_response_count(survey['id'])
            status_icon = "🟢" if survey['status'] == 'active' else "🔴"
            
            print(f"{survey['id']:<5} "
                  f"{survey['name'][:34]:<35} "
                  f"{survey['region'][:14]:<15} "
                  f"{status_icon} {survey['status']:<8} "
                  f"{response_count:<10}")
    
    def _display_recent_activity(self):
        """Display recent activity"""
        print("\n📌 RECENT ACTIVITY")
        print("-" * 80)
        
        # Get recent responses across all surveys
        query = """
            SELECT sr.*, s.name as survey_name 
            FROM survey_responses sr
            JOIN surveys s ON sr.survey_id = s.id
            ORDER BY sr.submitted_at DESC
            LIMIT 5
        """
        recent_responses = self.db.fetch_all(query)
        
        if not recent_responses:
            print("No recent activity.")
            return
        
        for response in recent_responses:
            print(f"• {response['submitted_at']} - Survey: {response['survey_name']} "
                  f"- Respondent: {response['respondent_id']}")
    
    def generate_survey_report(self, survey_id: int) -> str:
        """Generate a detailed report for a specific survey"""
        survey = self.db.get_survey_by_id(survey_id)
        if not survey:
            return f"Survey {survey_id} not found"
        
        responses = self.db.get_survey_responses(survey_id)
        response_count = len(responses)
        
        report = []
        report.append("\n" + "=" * 80)
        report.append(f"SURVEY REPORT: {survey['name']}")
        report.append("=" * 80)
        report.append(f"\nSurvey ID:        {survey['id']}")
        report.append(f"Description:      {survey['description']}")
        report.append(f"Region:           {survey['region']}")
        report.append(f"Status:           {survey['status']}")
        report.append(f"Start Date:       {survey['start_date']}")
        report.append(f"End Date:         {survey['end_date']}")
        report.append(f"Created:          {survey['created_at']}")
        report.append(f"\nTotal Responses:  {response_count}")
        
        if response_count > 0:
            report.append(f"\n{'-' * 80}")
            report.append("RESPONSE STATISTICS")
            report.append(f"{'-' * 80}")
            
            # Analyze response data
            aggregated = self._analyze_responses(responses)
            for key, value in aggregated.items():
                report.append(f"{key}: {value}")
        
        report.append("=" * 80)
        
        return "\n".join(report)
    
    def _analyze_responses(self, responses: List[Dict]) -> Dict:
        """Analyze response data for reporting"""
        analysis = {}
        
        if not responses:
            return analysis
        
        # Count unique respondents
        unique_respondents = set(r['respondent_id'] for r in responses)
        analysis['Unique Respondents'] = len(unique_respondents)
        
        # Analyze submission timeline
        dates = [r['submitted_at'].split(' ')[0] for r in responses]
        date_counts = {}
        for date in dates:
            date_counts[date] = date_counts.get(date, 0) + 1
        
        analysis['Submissions by Date'] = date_counts
        
        # Analyze locations if available
        locations = [r.get('location', 'Unknown') for r in responses]
        location_counts = {}
        for loc in locations:
            if loc and loc != 'Unknown':
                location_counts[loc] = location_counts.get(loc, 0) + 1
        
        if location_counts:
            analysis['Responses by Location'] = location_counts
        
        return analysis
    
    def display_survey_details(self, survey_id: int):
        """Display detailed information for a specific survey"""
        report = self.generate_survey_report(survey_id)
        print(report)
    
    def export_dashboard_html(self, output_file: str = "dashboard.html"):
        """Export dashboard as HTML file for viewing in browser"""
        surveys = self.db.get_all_surveys()
        
        html = []
        html.append("<!DOCTYPE html>")
        html.append("<html><head>")
        html.append("<title>FAO Survey Monitoring Dashboard</title>")
        html.append("<style>")
        html.append("body { font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }")
        html.append("h1 { color: #2c3e50; border-bottom: 3px solid #3498db; padding-bottom: 10px; }")
        html.append("table { width: 100%; border-collapse: collapse; background: white; margin: 20px 0; }")
        html.append("th, td { padding: 12px; text-align: left; border: 1px solid #ddd; }")
        html.append("th { background: #3498db; color: white; }")
        html.append("tr:hover { background: #f1f1f1; }")
        html.append(".summary { background: white; padding: 20px; margin: 20px 0; border-radius: 5px; }")
        html.append(".active { color: green; font-weight: bold; }")
        html.append(".closed { color: red; font-weight: bold; }")
        html.append("</style>")
        html.append("</head><body>")
        html.append("<h1>🌾 FAO Survey Monitoring Dashboard</h1>")
        
        # Summary section
        total_surveys = len(surveys)
        active_surveys = sum(1 for s in surveys if s['status'] == 'active')
        total_responses = sum(self.db.get_response_count(s['id']) for s in surveys)
        
        html.append("<div class='summary'>")
        html.append(f"<h2>System Overview</h2>")
        html.append(f"<p><strong>Total Surveys:</strong> {total_surveys}</p>")
        html.append(f"<p><strong>Active Surveys:</strong> {active_surveys}</p>")
        html.append(f"<p><strong>Total Responses:</strong> {total_responses}</p>")
        html.append(f"<p><strong>Generated:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>")
        html.append("</div>")
        
        # Surveys table
        html.append("<h2>Survey List</h2>")
        html.append("<table>")
        html.append("<tr><th>ID</th><th>Name</th><th>Region</th><th>Status</th><th>Responses</th><th>Start Date</th></tr>")
        
        for survey in surveys:
            response_count = self.db.get_response_count(survey['id'])
            status_class = 'active' if survey['status'] == 'active' else 'closed'
            html.append(f"<tr>")
            html.append(f"<td>{survey['id']}</td>")
            html.append(f"<td>{survey['name']}</td>")
            html.append(f"<td>{survey['region']}</td>")
            html.append(f"<td class='{status_class}'>{survey['status'].upper()}</td>")
            html.append(f"<td>{response_count}</td>")
            html.append(f"<td>{survey['start_date']}</td>")
            html.append(f"</tr>")
        
        html.append("</table>")
        html.append("</body></html>")
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(html))
        
        logger.info(f"Dashboard exported to {output_file}")
        print(f"\n✓ Dashboard exported to {output_file}")
