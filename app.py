from flask import Flask
from redis import Redis
import os
import socket




redis_host = os.getenv("REDIS_HOST",'redis')
redis_port = int(os.getenv("REDIS_PORT", "6379"))
r = Redis(host= redis_host, port= redis_port, decode_responses=True)

app = Flask(__name__)



@app.route('/')
def hello_world():
    hostname = socket.gethostname()
    return f'Hello from {hostname}'

@app.route('/count')
def count():
    value = r.incr("visits")
    return f'Visit count: {value}'


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
