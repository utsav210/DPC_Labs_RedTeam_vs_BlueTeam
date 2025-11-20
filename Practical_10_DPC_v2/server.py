import logging
from flask import Flask, request, abort

app = Flask(__name__)

# Configure logging to file
log_format = '%(asctime)s - %(remote_addr)s - %(method)s - %(url)s - %(status)s'
logging.basicConfig(filename='access.log', level=logging.INFO, format='%(message)s')

@app.after_request
def log_request(response):
    # Custom logging to mimic Apache/Nginx access logs
    log_entry = f"{request.remote_addr} - {request.method} {request.path} {response.status_code}"
    app.logger.info(log_entry)
    return response

@app.route('/')
def home():
    return "Welcome to the Mock Server! <br> <a href='/login'>Login</a>"

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == 'admin' and password == 'securepassword':
            return "Login Successful", 200
        else:
            return "Login Failed", 401
    return '''
        <form method="post">
            Username: <input type="text" name="username"><br>
            Password: <input type="password" name="password"><br>
            <input type="submit" value="Login">
        </form>
    '''

@app.route('/admin')
def admin():
    abort(403)

@app.route('/backup')
def backup():
    abort(403)

@app.route('/config')
def config():
    abort(403)

@app.route('/db.sql')
def db_dump():
    abort(404)

if __name__ == '__main__':
    # Run on port 5000
    print("Starting Mock Server on port 5000...")
    app.run(host='0.0.0.0', port=5000, debug=False)
