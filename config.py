"""
SmolAgent Text2SQL Configuration
"""
import os
from dataclasses import dataclass
from typing import Dict, List


@dataclass
class DatabaseConfig:
    """Database configuration for text2sql agent"""
    tables: Dict[str, Dict[str, str]]  # table_name -> {column_name: data_type}
    
    def __init__(self):
        self.tables = {
            'users': {
                'id': 'INTEGER PRIMARY KEY',
                'name': 'TEXT NOT NULL',
                'email': 'TEXT UNIQUE',
                'age': 'INTEGER',
                'created_at': 'TIMESTAMP DEFAULT CURRENT_TIMESTAMP'
            },
            'orders': {
                'id': 'INTEGER PRIMARY KEY',
                'user_id': 'INTEGER',
                'product': 'TEXT NOT NULL',
                'amount': 'DECIMAL(10,2)',
                'order_date': 'TIMESTAMP DEFAULT CURRENT_TIMESTAMP'
            },
            'products': {
                'id': 'INTEGER PRIMARY KEY',
                'name': 'TEXT NOT NULL',
                'price': 'DECIMAL(10,2)',
                'category': 'TEXT',
                'stock': 'INTEGER DEFAULT 0'
            }
        }


@dataclass
class AgentConfig:
    """SmolAgent configuration"""
    name: str = "text2sql_agent"
    version: str = "1.0.0"
    description: str = "A smol agent that converts natural language to SQL queries"
    database_config: DatabaseConfig = None
    
    def __post_init__(self):
        if self.database_config is None:
            self.database_config = DatabaseConfig()


# Global configuration instance
CONFIG = AgentConfig()