from flask import Flask
from flask_cors import CORS
from controllers.calculadora_controller import bp as calculadora_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(calculadora_bp)

@app.route('/')
def index():
    return "API de Calculadora funcionando"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
