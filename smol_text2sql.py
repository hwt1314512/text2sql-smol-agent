#!/usr/bin/env python3
"""
SmolAgent-based Text-to-SQL Agent
A minimal, efficient text-to-SQL converter using smolagent principles
"""

import re
import json
from typing import Dict, List, Optional, Any
from dataclasses import dataclass


@dataclass
class SmolTableSchema:
    """Minimal table schema representation"""
    name: str
    columns: List[str]  # Just column names for simplicity
    column_types: Dict[str, str]  # column -> type mapping


class SmolText2SQL:
    """
    SmolAgent-style Text-to-SQL converter
    - Minimal dependencies
    - Rule-based with pattern matching
    - Fast and lightweight
    - No external ML models
    """
    
    def __init__(self):
        self.tables = {}
        self._setup_default_schemas()
    
    def _setup_default_schemas(self):
        """Setup simple default schemas"""
        # Users table
        self.tables['users'] = SmolTableSchema(
            name='users',
            columns=['id', 'name', 'email', 'age', 'created_at'],
            column_types={
                'id': 'int',
                'name': 'str', 
                'email': 'str',
                'age': 'int',
                'created_at': 'datetime'
            }
        )
        
        # Orders table
        self.tables['orders'] = SmolTableSchema(
            name='orders',
            columns=['id', 'user_id', 'product', 'amount', 'order_date'],
            column_types={
                'id': 'int',
                'user_id': 'int',
                'product': 'str',
                'amount': 'float',
                'order_date': 'datetime'
            }
        )
        
        # Products table  
        self.tables['products'] = SmolTableSchema(
            name='products',
            columns=['id', 'name', 'price', 'category', 'stock'],
            column_types={
                'id': 'int',
                'name': 'str',
                'price': 'float',
                'category': 'str',
                'stock': 'int'
            }
        )
    
    def add_table(self, name: str, columns: List[str], column_types: Dict[str, str] = None):
        """Add a custom table schema"""
        if column_types is None:
            column_types = {col: 'str' for col in columns}
        self.tables[name] = SmolTableSchema(name, columns, column_types)
    
    def get_tables(self) -> List[str]:
        """Get available table names"""
        return list(self.tables.keys())
    
    def convert(self, text: str) -> Dict[str, Any]:
        """
        Convert natural language to SQL
        
        Args:
            text: Natural language query
            
        Returns:
            dict with 'sql' and 'metadata' keys
        """
        try:
            # Normalize input
            query = text.strip().lower()
            
            # Detect query intent
            if self._is_count_query(query):
                result = self._build_count_query(query)
            elif self._is_aggregate_query(query):
                result = self._build_aggregate_query(query)
            else:
                result = self._build_select_query(query)
                
            return {
                'sql': result['sql'],
                'metadata': {
                    'table': result.get('table', 'unknown'),
                    'columns': result.get('columns', []),
                    'conditions': result.get('conditions', []),
                    'query_type': result.get('type', 'select')
                }
            }
            
        except Exception as e:
            return {
                'sql': f"-- Error: {str(e)}",
                'metadata': {'error': str(e)}
            }
    
    def _is_count_query(self, query: str) -> bool:
        """Check if query is a count query"""
        count_keywords = ['count', 'how many', 'number of', 'total number']
        return any(kw in query for kw in count_keywords)
    
    def _is_aggregate_query(self, query: str) -> bool:
        """Check if query is an aggregate query"""
        agg_keywords = ['sum', 'total', 'average', 'avg', 'max', 'min']
        return any(kw in query for kw in agg_keywords)
    
    def _extract_table(self, query: str) -> str:
        """Extract table name from query"""
        for table in self.get_tables():
            if table in query:
                return table
        return 'users'  # default fallback
    
    def _extract_columns(self, query: str, table: str) -> List[str]:
        """Extract columns mentioned in query"""
        if table not in self.tables:
            return []
        
        columns = []
        table_schema = self.tables[table]
        
        for col in table_schema.columns:
            if col in query:
                columns.append(col)
                
        return columns if columns else ['*']
    
    def _extract_conditions(self, query: str, table: str) -> List[str]:
        """Extract WHERE conditions"""
        if table not in self.tables:
            return []
            
        conditions = []
        table_schema = self.tables[table]
        
        # Age conditions
        if 'age' in table_schema.columns:
            age_match = re.search(r'age\s*(?:greater than|more than|over|above)\s*(\d+)', query)
            if age_match:
                conditions.append(f"age > {age_match.group(1)}")
            
            age_match = re.search(r'age\s*(?:less than|under|below)\s*(\d+)', query)
            if age_match:
                conditions.append(f"age < {age_match.group(1)}")
            
            age_exact = re.search(r'age\s*(?:is|=)\s*(\d+)', query)
            if age_exact:
                conditions.append(f"age = {age_exact.group(1)}")
        
        # Name conditions
        if 'name' in table_schema.columns:
            name_match = re.search(r"(?:name|called?)\s*(?:is|=)\s*['\"]?(\w+)", query)
            if name_match:
                conditions.append(f"name = '{name_match.group(1)}'")
        
        # Email conditions  
        if 'email' in table_schema.columns:
            email_match = re.search(r"(?:email)\s*(?:is|=)\s*['\"]?([\w\.-]+@[\w\.-]+)", query)
            if email_match:
                conditions.append(f"email = '{email_match.group(1)}'")
        
        return conditions
    
    def _build_select_query(self, query: str) -> Dict[str, Any]:
        """Build SELECT query"""
        table = self._extract_table(query)
        columns = self._extract_columns(query, table)
        conditions = self._extract_conditions(query, table)
        
        sql = f"SELECT {', '.join(columns)} FROM {table}"
        if conditions:
            sql += f" WHERE {' AND '.join(conditions)}"
        
        return {
            'sql': sql + ';',
            'table': table,
            'columns': columns,
            'conditions': conditions,
            'type': 'select'
        }
    
    def _build_count_query(self, query: str) -> Dict[str, Any]:
        """Build COUNT query"""
        table = self._extract_table(query)
        conditions = self._extract_conditions(query, table)
        
        sql = f"SELECT COUNT(*) FROM {table}"
        if conditions:
            sql += f" WHERE {' AND '.join(conditions)}"
            
        return {
            'sql': sql + ';',
            'table': table,
            'conditions': conditions,
            'type': 'count'
        }
    
    def _build_aggregate_query(self, query: str) -> Dict[str, Any]:
        """Build aggregate query (SUM, AVG, etc.)"""
        table = self._extract_table(query)
        conditions = self._extract_conditions(query, table)
        
        # Determine aggregate function
        if any(kw in query for kw in ['sum', 'total']):
            agg_func = 'SUM'
        elif any(kw in query for kw in ['average', 'avg']):
            agg_func = 'AVG'
        elif 'max' in query:
            agg_func = 'MAX'
        elif 'min' in query:
            agg_func = 'MIN'
        else:
            agg_func = 'SUM'
        
        # Determine column to aggregate
        numeric_cols = []
        if table in self.tables:
            for col, col_type in self.tables[table].column_types.items():
                if col_type in ['int', 'float']:
                    numeric_cols.append(col)
        
        agg_col = numeric_cols[0] if numeric_cols else 'amount'
        
        sql = f"SELECT {agg_func}({agg_col}) FROM {table}"
        if conditions:
            sql += f" WHERE {' AND '.join(conditions)}"
            
        return {
            'sql': sql + ';',
            'table': table,
            'aggregate_function': agg_func,
            'aggregate_column': agg_col,
            'conditions': conditions,
            'type': 'aggregate'
        }


# Simple CLI interface for testing
if __name__ == "__main__":
    agent = SmolText2SQL()
    
    test_queries = [
        "Find all users",
        "Get users older than 25",
        "Show users with name John", 
        "Count all orders",
        "Total amount of orders",
        "Average price of products"
    ]
    
    print("=== SmolAgent Text-to-SQL Demo ===\n")
    
    for query in test_queries:
        result = agent.convert(query)
        print(f"Query: {query}")
        print(f"SQL: {result['sql']}")
        print(f"Metadata: {json.dumps(result['metadata'], indent=2)}")
        print("-" * 60)