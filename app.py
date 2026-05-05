import time
import redis
from flask import Flask
import socket       

app = Flask(__name__)
cache = redis.Redis(host='redis', port=6379)

def get_hit_count():
    retries = 5
    while True:
        try:
            return cache.incr('hits')
        except redis.exceptions.ConnectionError:
            if retries == 0:
                raise
            retries -= 1
            time.sleep(0.5)

@app.route('/')
def hello():
    count = get_hit_count()
    hostname = socket.gethostname()
    return f"Hello! Count: {count} from {hostname}\n"

# 🔥 ADD THIS PART
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000,debug=False)