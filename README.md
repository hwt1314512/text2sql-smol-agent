# Text2SQL Agent based on SmolAgent

A lightweight, modular text-to-SQL agent built using the smolagent pattern.

## Features
- Simple and clean architecture
- Easy to extend and modify
- Modular components for parsing, planning, and execution
- Built-in table schema management
- Natural language to SQL conversion

## Architecture
- **Parser**: Extracts intent and entities from natural language
- **Planner**: Determines the SQL query structure needed
- **Executor**: Generates the final SQL query
- **Schema Manager**: Manages database table schemas

## Usage
```python
from text2sql_smol import Text2SQLAgent

agent = Text2SQLAgent()
result = agent.process("Find all users older than 25")
print(result.sql)
```