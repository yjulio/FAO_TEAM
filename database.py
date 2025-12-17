"""
Database management for FAO Survey Monitoring System
Handles all database operations using SQLite
"""

import sqlite3
import json
from datetime import datetime
from typing import Optional, List, Dict, Any
import logging

logger = logging.getLogger(__name__)


class Database:
    """Database handler for survey monitoring system"""
    
    def __init__(self, db_path: str = "fao_surveys.db"):
        """Initialize database connection and create tables"""
        self.db_path = db_path
        self.conn = None
        self.connect()
        self.create_tables()
    
    def connect(self):
        """Establish database connection"""
        try:
            self.conn = sqlite3.connect(self.db_path)
            self.conn.row_factory = sqlite3.Row
            logger.info(f"Connected to database: {self.db_path}")
        except sqlite3.Error as e:
            logger.error(f"Database connection error: {str(e)}")
            raise
    
    def create_tables(self):
        """Create database tables if they don't exist"""
        cursor = self.conn.cursor()
        
        # Surveys table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS surveys (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT,
                region TEXT,
                start_date TEXT,
                end_date TEXT,
                status TEXT DEFAULT 'active',
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Survey responses table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS survey_responses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                survey_id INTEGER NOT NULL,
                respondent_id TEXT NOT NULL,
                response_data TEXT NOT NULL,
                submitted_at TEXT DEFAULT CURRENT_TIMESTAMP,
                location TEXT,
                FOREIGN KEY (survey_id) REFERENCES surveys (id)
            )
        """)
        
        # Survey metrics table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS survey_metrics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                survey_id INTEGER NOT NULL,
                metric_name TEXT NOT NULL,
                metric_value REAL,
                recorded_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (survey_id) REFERENCES surveys (id)
            )
        """)
        
        # Respondents table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS respondents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                respondent_id TEXT UNIQUE NOT NULL,
                name TEXT,
                contact_info TEXT,
                region TEXT,
                registration_date TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Survey questions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS survey_questions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                survey_id INTEGER NOT NULL,
                question_text TEXT NOT NULL,
                question_type TEXT NOT NULL,
                is_required INTEGER DEFAULT 1,
                order_number INTEGER,
                FOREIGN KEY (survey_id) REFERENCES surveys (id)
            )
        """)
        
        self.conn.commit()
        logger.info("Database tables created successfully")
    
    def execute_query(self, query: str, params: tuple = ()) -> Optional[sqlite3.Cursor]:
        """Execute a database query"""
        try:
            cursor = self.conn.cursor()
            cursor.execute(query, params)
            self.conn.commit()
            return cursor
        except sqlite3.Error as e:
            logger.error(f"Query execution error: {str(e)}")
            self.conn.rollback()
            raise
    
    def fetch_one(self, query: str, params: tuple = ()) -> Optional[Dict]:
        """Fetch a single row from the database"""
        try:
            cursor = self.conn.cursor()
            cursor.execute(query, params)
            row = cursor.fetchone()
            return dict(row) if row else None
        except sqlite3.Error as e:
            logger.error(f"Fetch one error: {str(e)}")
            return None
    
    def fetch_all(self, query: str, params: tuple = ()) -> List[Dict]:
        """Fetch all rows from a query"""
        try:
            cursor = self.conn.cursor()
            cursor.execute(query, params)
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
        except sqlite3.Error as e:
            logger.error(f"Fetch all error: {str(e)}")
            return []
    
    def insert_survey(self, name: str, description: str, region: str, 
                     start_date: str, end_date: str) -> int:
        """Insert a new survey"""
        query = """
            INSERT INTO surveys (name, description, region, start_date, end_date)
            VALUES (?, ?, ?, ?, ?)
        """
        cursor = self.execute_query(query, (name, description, region, start_date, end_date))
        return cursor.lastrowid
    
    def insert_response(self, survey_id: int, respondent_id: str, 
                       response_data: dict, location: str = None) -> int:
        """Insert a survey response"""
        query = """
            INSERT INTO survey_responses (survey_id, respondent_id, response_data, location)
            VALUES (?, ?, ?, ?)
        """
        data_json = json.dumps(response_data)
        cursor = self.execute_query(query, (survey_id, respondent_id, data_json, location))
        return cursor.lastrowid
    
    def get_survey_by_id(self, survey_id: int) -> Optional[Dict]:
        """Get a survey by ID"""
        query = "SELECT * FROM surveys WHERE id = ?"
        return self.fetch_one(query, (survey_id,))
    
    def get_all_surveys(self) -> List[Dict]:
        """Get all surveys"""
        query = "SELECT * FROM surveys ORDER BY created_at DESC"
        return self.fetch_all(query)
    
    def get_survey_responses(self, survey_id: int) -> List[Dict]:
        """Get all responses for a survey"""
        query = """
            SELECT * FROM survey_responses 
            WHERE survey_id = ?
            ORDER BY submitted_at DESC
        """
        responses = self.fetch_all(query, (survey_id,))
        # Parse JSON data
        for response in responses:
            response['response_data'] = json.loads(response['response_data'])
        return responses
    
    def get_response_count(self, survey_id: int) -> int:
        """Get the number of responses for a survey"""
        query = "SELECT COUNT(*) as count FROM survey_responses WHERE survey_id = ?"
        result = self.fetch_one(query, (survey_id,))
        return result['count'] if result else 0
    
    def update_survey_status(self, survey_id: int, status: str):
        """Update survey status"""
        query = "UPDATE surveys SET status = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?"
        self.execute_query(query, (status, survey_id))
    
    def insert_metric(self, survey_id: int, metric_name: str, metric_value: float):
        """Insert a survey metric"""
        query = """
            INSERT INTO survey_metrics (survey_id, metric_name, metric_value)
            VALUES (?, ?, ?)
        """
        self.execute_query(query, (survey_id, metric_name, metric_value))
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
            logger.info("Database connection closed")
