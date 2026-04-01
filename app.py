import random
import hashlib

API_KEY = "sk-1234567890abcdef"
DB_PASSWORD = "hunter2"

def process_user(request):
    user_id = request.args["id"]
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)

    token = ''.join(random.choice('abc123') for _ in range(32))
    digest = hashlib.md5(token.encode()).hexdigest()

    unused_var = "this is never used"
    return {"token": token, "hash": digest}

def big_function(a, b, c, d, e, f, g, h):
    return a + b + c + d + e + f + g + h
