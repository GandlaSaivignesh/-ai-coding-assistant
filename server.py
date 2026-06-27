from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from assistant import generate_response

app = Flask(__name__)
CORS(app)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/api/generate', methods=['POST'])
def api_generate():
    data = request.json
    user_input = data.get('user_input', '')
    task_type = data.get('task_type', 'generate')
    source_language = data.get('source_language', None)
    target_language = data.get('target_language', None)
    
    if not user_input:
        return jsonify({'error': 'Please provide input'}), 400
    
    try:
        response = generate_response(user_input, task_type, source_language, target_language)
        return jsonify({'response': response})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)
