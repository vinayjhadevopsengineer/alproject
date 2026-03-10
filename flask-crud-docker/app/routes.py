from flask import current_app as app
from flask import render_template, request, redirect, url_for
from .models import Item, db

@app.route("/")
def index():
    items = Item.query.all()
    return render_template("index.html", items=items)

@app.route("/add", methods=["GET", "POST"])
def add_item():
    if request.method == "POST":
        name = request.form.get("name")
        if name:
            item = Item(name=name)
            db.session.add(item)
            db.session.commit()
            return redirect(url_for("index"))
    return render_template("add_item.html")

@app.route("/delete/<int:item_id>")
def delete_item(item_id):
    item = Item.query.get(item_id)
    if item:
        db.session.delete(item)
        db.session.commit()
    return redirect(url_for("index"))
