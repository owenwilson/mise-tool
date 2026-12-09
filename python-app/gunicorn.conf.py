# gunicorn.conf.py
bind = "0.0.0.0:5000"
workers = 4
certfile = "cert.pem"
keyfile = "key.pem"

