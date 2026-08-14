## MYSQL DB Connection
Create Database:
CREATE DATABASE employee_db;
USE employee_db;

Create Table:
CREATE TABLE employee(
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    salary INT,
    department VARCHAR(100)
);

## How to run the app
pip install -r requirements.txt
pip install mysql-connector-python
python3 app.py

## Flask
Flask is a Python web framework used to build web applications and REST APIs.

## Components of Flask

| Component        | Description                                                                          | Example                              |
| -----------------| ------------------------------------------------------------------------------------ | -------------------------------------|
| Flask()          | Creates the Flask application object. This is the starting point of every Flask app. | app = Flask(__name__)                |
| @app.route()     | Maps a URL to a Python function (called a route or endpoint).                        | @app.route("/")                      |
| render_template()| Renders an HTML page from the `templates` folder.                                    | return render_template("index.html") |
| request          | Reads data sent by the client (form data, query parameters, JSON, etc.).             | request.form["name"]                 |
| redirect()       | Redirects the user to another URL.                                                   | return redirect("/home")             |
| url_for()        | Generates URLs dynamically using the function name instead of hardcoding paths.      | return redirect(url_for("home"))     |
| session          | Stores user-specific data across multiple requests (e.g., logged-in user).           | session["username"] = "Harry"        |
| flash()          | Displays a temporary message (success, error, warning) on the next page.             | flash("Employee added successfully!")|
| abort()          | Stops request processing and returns an HTTP error.                                  | abort(404)                           |
| jsonify()        | Converts Python objects into JSON responses (commonly used for REST APIs).           | return jsonify({"name": "Harry"})    |
