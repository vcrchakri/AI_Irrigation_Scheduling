from flask import Flask
from flask_mysqldb import MySQL
from backend.routes import routes
import backend.config as config

app = Flask(__name__)
app.secret_key = 'supersecretkey'

# MySQL configurations
app.config['MYSQL_USER'] = config.MYSQL_USER
app.config['MYSQL_PASSWORD'] = config.MYSQL_PASSWORD
app.config['MYSQL_HOST'] = config.MYSQL_HOST
app.config['MYSQL_DB'] = config.MYSQL_DB

mysql = MySQL(app)

# Register blueprints
app.register_blueprint(routes)

if __name__ == '__main__':
    app.run(debug=True)