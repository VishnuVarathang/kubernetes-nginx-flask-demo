from flask import jsonify
import flask
import os

app = flask.Flask(__name__)

@app.route('/api/version')
def version():
    # We use an env variable so we can demonstrate rolling updates easily later
    version = os.environ.get("APP_VERSION", "v1.0")
    return jsonify({"backend": "Python API", "version": version, "status": "Healthy"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
