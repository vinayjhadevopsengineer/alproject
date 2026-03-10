# app/routes.py

from flask import Blueprint, request, jsonify, render_template
from .chatbot import ask_ai

main = Blueprint("main", __name__)

@main.route("/")
def home():
    return render_template("index.html")

@main.route("/chat", methods=["POST"])
def chat():
    data = request.json
    message = data["message"]
    reply = ask_ai(message)
    return jsonify({"reply": reply})
