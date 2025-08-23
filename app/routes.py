from typing import Optional

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from .db import get_db


bp = Blueprint("notes", __name__)


@bp.route("/")
def index():
    db = get_db()
    notes = db.execute(
        "SELECT id, title, content, created_at, updated_at FROM notes ORDER BY created_at DESC"
    ).fetchall()
    return render_template("index.html", notes=notes)


@bp.route("/notes/<int:note_id>")
def detail(note_id: int):
    db = get_db()
    note = db.execute(
        "SELECT id, title, content, created_at, updated_at FROM notes WHERE id = ?",
        (note_id,),
    ).fetchone()
    if note is None:
        abort(404)
    return render_template("detail.html", note=note)


@bp.route("/create", methods=["POST"])
def create():
    title: Optional[str] = request.form.get("title")
    content: Optional[str] = request.form.get("content")

    if not title or title.strip() == "":
        flash("Title is required.")
        return redirect(url_for("notes.index"))

    db = get_db()
    db.execute(
        "INSERT INTO notes (title, content) VALUES (?, ?)", (title.strip(), content)
    )
    db.commit()
    return redirect(url_for("notes.index"))


@bp.route("/notes/<int:note_id>/update", methods=["POST"])
def update(note_id: int):
    title: Optional[str] = request.form.get("title")
    content: Optional[str] = request.form.get("content")

    if not title or title.strip() == "":
        flash("Title is required.")
        return redirect(url_for("notes.detail", note_id=note_id))

    db = get_db()
    result = db.execute(
        "UPDATE notes SET title = ?, content = ? WHERE id = ?",
        (title.strip(), content, note_id),
    )
    db.commit()
    if result.rowcount == 0:
        abort(404)
    return redirect(url_for("notes.detail", note_id=note_id))


@bp.route("/notes/<int:note_id>/delete", methods=["POST"])
def delete(note_id: int):
    db = get_db()
    result = db.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    db.commit()
    if result.rowcount == 0:
        abort(404)
    return redirect(url_for("notes.index"))

