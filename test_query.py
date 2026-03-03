#!/usr/bin/env python3
"""
Test the smol text2sql agent with custom table
"""

from smol_text2sql import SmolText2SQL

# Create agent instance
agent = SmolText2SQL()

# Add custom table 'a' with age column
agent.add_table('a', ['age'], {'age': 'int'})

# Test query
query = "从表a中查询出age>15的前10个人"
result = agent.convert(query)

print("Query:", query)
print("Generated SQL:", result['sql'])
print("Metadata:", result['metadata'])