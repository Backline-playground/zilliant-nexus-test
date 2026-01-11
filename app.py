"""
Zilliant test application for vulnerability scanning with Nexus repository.
This is a test application for Backline's SCA remediation with Nexus integration.
"""

import os
from flask import Flask, jsonify
import numpy as np
import pandas as pd
import yaml
from PIL import Image
import requests
from jinja2 import Template
from zilliant_internal_utils import get_config, format_output, validate_input

app = Flask(__name__)


@app.route("/")
def index():
    """Health check endpoint."""
    config = get_config()
    return jsonify({"status": "ok", "message": "Zilliant test application running", "config": config})


@app.route("/data")
def get_data():
    """Sample data endpoint using pandas and numpy."""
    data = pd.DataFrame({
        "values": np.random.randn(10),
        "categories": ["A", "B"] * 5
    })
    return jsonify(data.to_dict())


@app.route("/template")
def render_template():
    """Sample template rendering using Jinja2."""
    template = Template("Hello {{ name }}!")
    return template.render(name="Zilliant")


@app.route("/validate/<data>")
def validate(data: str):
    """Validate input using internal utils."""
    try:
        validate_input(data)
        return jsonify({"valid": True, "formatted": format_output(data)})
    except ValueError as e:
        return jsonify({"valid": False, "error": str(e)}), 400


@app.route("/config")
def load_config():
    """Load configuration from YAML file."""
    config_path = "config.yaml"
    if os.path.exists(config_path):
        with open(config_path) as f:
            config = yaml.safe_load(f)
            return jsonify({"config": config})
    else:
        return jsonify({"error": f"Config file not found: {config_path}"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
