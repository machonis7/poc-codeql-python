"""HTTP endpoints: untrusted request data flows into sinks in other modules."""

import pickle

from flask import Flask, request

from app import repository, services

app = Flask(__name__)


@app.route("/backup")
def backup():
    target = request.args.get("target", "")
    return {"rc": services.run_backup(target)}  # -> OS command injection in services.py


@app.route("/users")
def find_user():
    name = request.form["name"]
    return {"user": repository.find_user(name)}  # -> SQL injection in repository.py


@app.route("/session", methods=["POST"])
def restore_session():
    return {"session": pickle.loads(request.data)}  # unsafe deserialization of request body


@app.route("/download")
def download():
    file_name = request.args["file"]
    with open("/srv/exports/" + file_name, "rb") as handle:  # path traversal
        return handle.read()
