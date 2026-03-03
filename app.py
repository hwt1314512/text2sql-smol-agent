#!/usr/bin/env python3
"""
SmolAgent Text-to-SQL Application
Simple and minimal text-to-SQL agent using smolagent principles
"""

from smol_text2sql import SmolText2SQLAgent
from flask import Flask, request, jsonify, render_template_string

# Initialize the smol agent
agent = SmolText2SQLAgent()

# Flask app
app = Flask(__name__)

# Simple HTML template
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Smol Text2SQL Agent</title>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }
        .container { background: #f5f5f5; padding: 20px; border-radius: 8px; }
        textarea { width: 100%; height: 100px; padding: 10px; margin: 10px 0; }
        button { background: #007bff; color: white; padding: 10px 20px; border: none; border-radius: 4px; cursor: pointer; }
        button:hover { background: #0056b3; }
        .result { margin-top: 20px; padding: 15px; background: white; border-radius: 4px; }
        .sql { font-family: monospace; background: #f8f9fa; padding: 10px; border-left: 4px solid #007bff; }
        .explanation { margin-top: 10px; color: #666; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Smol Text2SQL Agent</h1>
        <p>基于smolagent原则的轻量级text-to-SQL转换器</p>
        
        <form id="queryForm">
            <label for="textInput">输入自然语言查询:</label><br>
            <textarea id="textInput" placeholder="例如: '查找年龄大于25的用户'"></textarea><br>
            <button type="submit">转换为SQL</button>
        </form>
        
        <div id="result" class="result" style="display:none;">
            <h3>结果:</h3>
            <div class="sql" id="sqlOutput"></div>
            <div class="explanation" id="explanationOutput"></div>
        </div>
    </div>

    <script>
        document.getElementById('queryForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            const textInput = document.getElementById('textInput').value;
            
            const response = await fetch('/convert', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({query: textInput})
            });
            
            const result = await response.json();
            document.getElementById('sqlOutput').textContent = result.sql;
            document.getElementById('explanationOutput').textContent = result.explanation;
            document.getElementById('result').style.display = 'block';
        });
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/convert', methods=['POST'])
def convert_text_to_sql():
    data = request.get_json()
    query_text = data.get('query', '')
    
    if not query_text:
        return jsonify({'error': 'Query text is required'}), 400
    
    result = agent.text_to_sql(query_text)
    return jsonify(result)

@app.route('/tables')
def get_tables():
    return jsonify({'tables': agent.get_available_tables()})

if __name__ == '__main__':
    print("Smol Text2SQL Agent starting on port 8082...")
    print("Available tables:", agent.get_available_tables())
    app.run(host='0.0.0.0', port=8082, debug=True)