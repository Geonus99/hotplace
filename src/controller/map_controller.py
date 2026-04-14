from flask import Blueprint, jsonify, render_template
from src.service.festival_service import get_festivals
from src.service.tourist_service import get_tourists

map_bp = Blueprint("map", __name__)

@map_bp.route("/")
def index():
    return render_template("map.html")

@map_bp.route("/api/festivals")
def festivals():
    data = get_festivals()
    return jsonify(data)

@map_bp.route("/api/tourists")
def tourists():
    data = get_tourists()
    return jsonify(data)