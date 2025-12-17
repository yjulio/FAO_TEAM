"""
Example usage of FAO Survey Monitoring System
Demonstrates various features and use cases
"""

from main import FAOMonitoringSystem
import json


def example_basic_usage():
    """Example: Basic survey creation and response collection"""
    print("\n" + "="*60)
    print("EXAMPLE 1: Basic Usage")
    print("="*60)
    
    system = FAOMonitoringSystem()
    
    # Create a survey
    survey_id = system.create_survey(
        name="Crop Yield Assessment 2025",
        description="Quarterly assessment of crop yields",
        region="West Africa",
        start_date="2025-01-01",
        end_date="2025-03-31"
    )
    
    print(f"✓ Created survey ID: {survey_id}")
    
    # Add responses
    responses = [
        {"respondent_id": "WA001", "data": {"crop": "Rice", "yield": 3.5, "area": 10}},
        {"respondent_id": "WA002", "data": {"crop": "Wheat", "yield": 4.2, "area": 15}},
        {"respondent_id": "WA003", "data": {"crop": "Corn", "yield": 5.1, "area": 12}}
    ]
    
    for resp in responses:
        system.add_survey_response(survey_id, resp["respondent_id"], resp["data"])
    
    print(f"✓ Added {len(responses)} responses")
    
    # Get statistics
    stats = system.get_survey_statistics(survey_id)
    print("\nStatistics:", json.dumps(stats, indent=2))
    
    system.close()


def example_multiple_surveys():
    """Example: Managing multiple surveys"""
    print("\n" + "="*60)
    print("EXAMPLE 2: Multiple Surveys")
    print("="*60)
    
    system = FAOMonitoringSystem()
    
    surveys = [
        {
            "name": "Livestock Health Survey",
            "description": "Annual livestock health monitoring",
            "region": "East Africa",
            "start_date": "2025-01-01",
            "end_date": "2025-12-31"
        },
        {
            "name": "Irrigation Systems Survey",
            "description": "Assessment of irrigation infrastructure",
            "region": "Asia",
            "start_date": "2025-06-01",
            "end_date": "2025-09-30"
        }
    ]
    
    for survey in surveys:
        survey_id = system.create_survey(**survey)
        print(f"✓ Created: {survey['name']} (ID: {survey_id})")
    
    # Show dashboard
    system.show_dashboard()
    
    system.close()


def example_data_export():
    """Example: Exporting survey data"""
    print("\n" + "="*60)
    print("EXAMPLE 3: Data Export")
    print("="*60)
    
    system = FAOMonitoringSystem()
    
    # Create survey and add data
    survey_id = system.create_survey(
        name="Food Security Assessment",
        description="Household food security survey",
        region="Southern Africa",
        start_date="2025-01-01",
        end_date="2025-06-30"
    )
    
    # Add sample data
    for i in range(5):
        system.add_survey_response(
            survey_id,
            f"HH{i+1:03d}",
            {
                "household_size": 4 + i,
                "food_security_score": 7.5 + (i * 0.3),
                "income_level": "Medium" if i % 2 == 0 else "Low"
            }
        )
    
    # Export data
    system.export_survey_data(survey_id, "food_security_export.csv")
    system.data_collector.export_to_json(survey_id, "food_security_export.json")
    
    print("✓ Data exported successfully")
    
    system.close()


def example_advanced_analytics():
    """Example: Advanced analytics and aggregation"""
    print("\n" + "="*60)
    print("EXAMPLE 4: Advanced Analytics")
    print("="*60)
    
    system = FAOMonitoringSystem()
    
    survey_id = system.create_survey(
        name="Agricultural Input Usage",
        description="Survey on fertilizer and seed usage",
        region="Central Africa",
        start_date="2025-01-01",
        end_date="2025-12-31"
    )
    
    # Add diverse data
    sample_data = [
        {"farmer_id": "F001", "fertilizer_kg": 120, "seed_kg": 50, "pesticide_l": 10},
        {"farmer_id": "F002", "fertilizer_kg": 95, "seed_kg": 40, "pesticide_l": 8},
        {"farmer_id": "F003", "fertilizer_kg": 150, "seed_kg": 60, "pesticide_l": 12},
        {"farmer_id": "F004", "fertilizer_kg": 110, "seed_kg": 45, "pesticide_l": 9},
        {"farmer_id": "F005", "fertilizer_kg": 130, "seed_kg": 55, "pesticide_l": 11}
    ]
    
    for data in sample_data:
        farmer_id = data.pop("farmer_id")
        system.add_survey_response(survey_id, farmer_id, data)
    
    # Get aggregated data
    aggregated = system.data_collector.get_aggregated_data(survey_id)
    print("\nAggregated Statistics:")
    print(json.dumps(aggregated, indent=2))
    
    system.close()


def example_survey_lifecycle():
    """Example: Complete survey lifecycle"""
    print("\n" + "="*60)
    print("EXAMPLE 5: Survey Lifecycle Management")
    print("="*60)
    
    system = FAOMonitoringSystem()
    
    # Create survey
    survey_id = system.create_survey(
        name="Market Price Survey",
        description="Weekly market price monitoring",
        region="Global",
        start_date="2025-01-01",
        end_date="2025-01-31"
    )
    
    print(f"✓ Survey created (ID: {survey_id})")
    
    # Add responses
    for day in range(1, 8):
        system.add_survey_response(
            survey_id,
            f"MARKET{day:02d}",
            {
                "commodity": "Maize",
                "price_per_kg": 2.5 + (day * 0.1),
                "volume_sold": 1000 + (day * 50)
            }
        )
    
    print(f"✓ Added weekly data")
    
    # Generate report
    report = system.dashboard.generate_survey_report(survey_id)
    print(report)
    
    # Close survey
    system.survey_manager.close_survey(survey_id)
    print(f"\n✓ Survey closed")
    
    system.close()


def run_all_examples():
    """Run all examples"""
    print("\n" + "="*60)
    print("FAO SURVEY MONITORING SYSTEM - EXAMPLES")
    print("="*60)
    
    try:
        example_basic_usage()
        example_multiple_surveys()
        example_data_export()
        example_advanced_analytics()
        example_survey_lifecycle()
        
        print("\n" + "="*60)
        print("ALL EXAMPLES COMPLETED SUCCESSFULLY")
        print("="*60)
        
    except Exception as e:
        print(f"\n✗ Error running examples: {str(e)}")


if __name__ == "__main__":
    run_all_examples()
