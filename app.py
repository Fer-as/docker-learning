from flask import Flask
from redis import Redis


r = Redis(host='redis', port=6379, decode_responses=True)

app = Flask(__name__)



@app.route('/')
def hello_world():
    return 'CoderCo Containers Session!'

@app.route('/count')
def count():
    value = r.incr("visits")
    return f'Visit count: {value}'


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
