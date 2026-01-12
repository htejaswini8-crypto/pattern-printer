from flask import Flask, render_template, request, jsonify
from patterns import generate_pattern

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    pattern_type = data.get('type')
    size = data.get('size', 5)
    symbol = data.get('symbol', '*')
    
    try:
        size = int(size)
        if size < 1 or size > 50:
            return jsonify({'error': 'Size must be between 1 and 50'}), 400
            
        result = generate_pattern(pattern_type, size, symbol)
        return jsonify({'pattern': result})
    except ValueError:
        return jsonify({'error': 'Invalid size'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
