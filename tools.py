"""
SmolAgent Tools for Text2SQL
Provides utility functions and tools for the text-to-SQL agent
"""

import re
import json
from typing import Dict, List, Optional, Any
from dataclasses import dataclass


@dataclass
class SQLQuery:
    """Represents a parsed SQL query"""
    original_text: str
    sql: str
    explanation: str
    confidence: float
    tables_involved: List[str]
    columns_involved: List[str]


class SchemaValidator:
    """Validates SQL queries against database schema"""
    
    def __init__(self, schema_config: Dict):
        self.schema = schema_config
    
    def validate_query(self, sql: str, table_name: str) -> bool:
        """Basic validation of SQL query against schema"""
        if table_name not in self.schema:
            return False
        
        # Check if referenced columns exist in the table
        columns_in_schema = set(self.schema[table_name].get('columns', {}).keys())
        
        # Extract column names from SQL (basic regex)
        column_pattern = r'\b(\w+)\b(?=\s*(?:FROM|WHERE|GROUP BY|ORDER BY|LIMIT|$))'
        columns_in_sql = set(re.findall(column_pattern, sql.upper()))
        
        # Remove SQL keywords and table names
        sql_keywords = {'SELECT', 'FROM', 'WHERE', 'GROUP', 'BY', 'ORDER', 'LIMIT', 'AND', 'OR', 'NOT', 'IS', 'NULL'}
        columns_in_sql = columns_in_sql - sql_keywords - {table_name.upper()}
        
        # Check if all columns in SQL exist in schema
        return columns_in_sql.issubset(columns_in_schema)


class QueryParser:
    """Parses natural language queries into structured format"""
    
    @staticmethod
    def extract_intent(query: str) -> str:
        """Extract the intent of the query"""
        query_lower = query.lower()
        
        if any(word in query_lower for word in ['count', 'how many', 'number of']):
            return 'count'
        elif any(word in query_lower for word in ['sum', 'total', 'average', 'avg', 'max', 'min']):
            return 'aggregate'
        elif any(word in query_lower for word in ['find', 'get', 'show', 'list', 'select']):
            return 'select'
        else:
            return 'select'
    
    @staticmethod
    def extract_entities(query: str) -> Dict[str, Any]:
        """Extract entities like table names, columns, values from query"""
        entities = {
            'tables': [],
            'columns': [],
            'values': [],
            'conditions': []
        }
        
        # This is a simplified version - in production, you'd use NLP libraries
        # or more sophisticated pattern matching
        
        return entities


class ResponseFormatter:
    """Formats the agent's response in a user-friendly way"""
    
    @staticmethod
    def format_response(sql_query: SQLQuery) -> Dict[str, Any]:
        """Format response as JSON with metadata"""
        return {
            'original_query': sql_query.original_text,
            'generated_sql': sql_query.sql,
            'explanation': sql_query.explanation,
            'confidence_score': sql_query.confidence,
            'metadata': {
                'tables_used': sql_query.tables_involved,
                'columns_used': sql_query.columns_involved,
                'query_type': QueryParser.extract_intent(sql_query.original_text)
            }
        }


def load_sample_data() -> Dict:
    """Load sample database schema for demonstration"""
    return {
        'users': {
            'columns': {
                'id': 'INTEGER PRIMARY KEY',
                'name': 'TEXT NOT NULL',
                'email': 'TEXT UNIQUE',
                'age': 'INTEGER',
                'created_at': 'DATETIME DEFAULT CURRENT_TIMESTAMP'
            },
            'description': 'User accounts table'
        },
        'orders': {
            'columns': {
                'id': 'INTEGER PRIMARY KEY',
                'user_id': 'INTEGER REFERENCES users(id)',
                'product_name': 'TEXT NOT NULL',
                'amount': 'DECIMAL(10,2)',
                'order_date': 'DATETIME DEFAULT CURRENT_TIMESTAMP'
            },
            'description': 'Customer orders table'
        },
        'products': {
            'columns': {
                'id': 'INTEGER PRIMARY KEY',
                'name': 'TEXT NOT NULL',
                'price': 'DECIMAL(10,2)',
                'category': 'TEXT',
                'stock_quantity': 'INTEGER DEFAULT 0'
            },
            'description': 'Product catalog table'
        }
    }


def get_available_tables() -> List[str]:
    """Get list of available tables"""
    sample_data = load_sample_data()
    return list(sample_data.keys())


def get_table_schema(table_name: str) -> Optional[Dict]:
    """Get schema for a specific table"""
    sample_data = load_sample_data()
    return sample_data.get(table_name)


# Example usage and testing
if __name__ == "__main__":
    # Test the tools
    print("Available tables:", get_available_tables())
    print("\nUsers table schema:")
    print(json.dumps(get_table_schema('users'), indent=2))