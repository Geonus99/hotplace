from flask import Flask
from src.controller.map_controller import map_bp

app = Flask(__name__)
app.register_blueprint(map_bp)

if __name__ == "__main__":
    app.run(debug=True, port=5001)