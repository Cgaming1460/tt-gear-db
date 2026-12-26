# Flask Documentation

> - Python Web Framework
> - Library: `flask`
> - Author: Armin Ronacher and contributors
> - Initial Release: 2010
> - License: BSD-3-Clause
> - Dependencies: Werkzeug, Jinja2, MarkupSafe, ItsDangerous, Click

> [!IMPORTANT]
> Flask is a **micro web framework**. It provides the core tools needed to build web applications, while leaving architectural decisions (databases, authentication, background tasks) to the developer.

---

# Table of Contents
- [Installation](#installation)
- [Core Concepts](#core-concepts)
- [The Application Object](#the-application-object)
- [Routing](#routing)
- [Request and Response Objects](#request-and-response-objects)
- [Templates (Jinja2)](#templates-jinja2)
- [Static Files](#static-files)
- [Forms and User Input](#forms-and-user-input)
- [JSON and APIs](#json-and-apis)
- [Blueprints](#blueprints)
- [Configuration](#configuration)
- [Error Handling](#error-handling)
- [Sessions and Cookies](#sessions-and-cookies)
- [Middleware and Hooks](#middleware-and-hooks)
- [Testing](#testing)
- [Deployment](#deployment)
- [Common Patterns and Best Practices](#common-patterns-and-best-practices)

---

# Installation

Install from PyPI:

```bash
pip install flask
```

Verify installation:

```python
import flask
print(flask.__version__)
```

---

# Core Concepts

## What Flask Provides

- URL routing
- Request / response handling
- Template rendering
- Development server
- Secure cookies

> [!NOTE]
> Flask does **not** include an ORM, authentication system, or admin panel by default.

---

# The Application Object

## Creating an App

```python
from flask import Flask

app = Flask(__name__)
```

## Running the Development Server

```python
if __name__ == "__main__":
    app.run(debug=True)
```

> [!WARNING]
> The built-in server is **not suitable for production**.

---

# Routing

## Basic Routes

```python
@app.route("/")
def index():
    return "Hello, World!"
```

## Variable Rules

```python
@app.route("/user/<username>")
def show_user(username):
    return f"User: {username}"
```

## HTTP Methods

```python
@app.route("/login", methods=["GET", "POST"])
def login():
    pass
```

---

# Request and Response Objects

## Accessing Request Data

```python
from flask import request

request.method
request.args
request.form
request.json
request.headers
```

## Creating Responses

```python
from flask import Response, make_response

return Response("OK", status=200)
```

---

# Templates (Jinja2)

## Rendering Templates

```python
from flask import render_template

@app.route("/")
def home():
    return render_template("index.html", name="User")
```

## Template Structure

```
project/
├── app.py
└── templates/
    └── index.html
```

---

# Static Files

Static files are served from the `static/` directory.

```python
url_for('static', filename='style.css')
```

Directory structure:

```
static/
├── css/
├── js/
└── images/
```

---

# Forms and User Input

## Accessing Form Data

```python
request.form['username']
```

## Query Parameters

```python
request.args.get('page', default=1, type=int)
```

> [!IMPORTANT]
> Always validate and sanitise **user input**.

---

# JSON and APIs

## Returning JSON

```python
from flask import jsonify

return jsonify(status="ok", data=[1, 2, 3])
```

## Receiving JSON

```python
request.get_json()
```

---

# Blueprints

Blueprints allow you to organise large applications.

```python
from flask import Blueprint

bp = Blueprint('auth', __name__)

@bp.route('/login')
def login():
    pass
```

Registering:

```python
app.register_blueprint(bp, url_prefix="/auth")
```

---

# Configuration

## Configuration Values

```python
app.config['DEBUG'] = True
app.config['SECRET_KEY'] = 'secret'
```

## From Object

```python
app.config.from_object('config.DevConfig')
```

---

# Error Handling

## Custom Error Pages

```python
@app.errorhandler(404)
def not_found(error):
    return "Not Found", 404
```

---

# Sessions and Cookies

## Sessions

```python
from flask import session

session['user_id'] = 1
```

## Cookies

```python
resp = make_response("OK")
resp.set_cookie('theme', 'dark')
```

---

# Middleware and Hooks

## Before and After Request

```python
@app.before_request
def before():
    pass

@app.after_request
def after(response):
    return response
```

---

# Testing

## Test Client

```python
app.testing = True
client = app.test_client()

response = client.get('/')
```

---

# Deployment

Common WSGI servers:

- Gunicorn
- uWSGI
- Waitress

Example:

```bash
gunicorn app:app
```

---

# Common Patterns and Best Practices

## Recommended Project Structure

```
project/
├── app/
│   ├── __init__.py
│   ├── routes.py
│   └── models.py
├── templates/
├── static/
└── run.py
```

## Best Practices

- Use Blueprints for scaling
- Keep logic out of templates
- Use environment variables for secrets
- Validate all user input

> [!IMPORTANT]
> Flask excels at **small to medium** applications and APIs when used with good structure.

---

# Summary

- Flask is lightweight and flexible
- Explicit is better than implicit
- Suitable for APIs, dashboards, and services
- Scales well with proper architecture

---

**End of Documentation**

