from flask import Flask, make_response, request, jsonify
import os

# create app flask
#app = Flask(
#    __name__,
#    instance_relative_config=False,
#    template_folder="templates",
#    static_folder="static"
#)

app = Flask(__name__)

@app.route("/")
def home():
#    return "Hello World!"
    if request.method != 'GET':
        return make_response('Malformed request', 400)
    my_dict = {'key': 'dictionary value'}
    headers = {"Content-Type": "application/json"}
    return make_response(jsonify(my_dict), 200, headers)

if __name__ == '__main__':
    host = os.getenv('FLASK_HOST', '0.0.0.0')
    port = int(os.getenv('FLASK_PORT', '5000'))
    cert = os.getenv('CERT_FILE', 'cert.pem')
    key = os.getenv('KEY_FILE', 'key.pem')
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'

    app.run(ssl_context=('cert.pem', 'key.pem'), host='0.0.0.0', port=5000)

