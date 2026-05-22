from flask import Flask
from flask_cors import CORS

from routes.blog_routes import blog_bp

app = Flask(__name__)

CORS(app)

app.register_blueprint(blog_bp)


@app.route('/')
def home():
    return {
        "message": "Prime Vidhiya Blog Management API Running"
    }


if __name__ == '__main__':
    app.run(debug=True)