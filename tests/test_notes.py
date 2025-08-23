from app.db import get_db


def test_healthcheck(client):
	resp = client.get("/healthz")
	assert resp.status_code == 200
	assert resp.get_json() == {"status": "ok"}


def test_index_empty(client):
	resp = client.get("/")
	assert resp.status_code == 200
	assert b"No notes yet." in resp.data


def test_create_note(client, app):
	resp = client.post("/create", data={"title": "First", "content": "hello"}, follow_redirects=True)
	assert resp.status_code == 200
	assert b"First" in resp.data

	with app.app_context():
		db = get_db()
		row = db.execute("SELECT COUNT(*) as c FROM notes").fetchone()
		assert row["c"] == 1


def test_detail_update_delete_flow(client, app):
	# Create
	client.post("/create", data={"title": "Note A", "content": "alpha"}, follow_redirects=True)
	with app.app_context():
		db = get_db()
		note = db.execute("SELECT id FROM notes WHERE title = ?", ("Note A",)).fetchone()
		note_id = note["id"]

	# Detail
	resp = client.get(f"/notes/{note_id}")
	assert resp.status_code == 200
	assert b"Note A" in resp.data

	# Update
	resp = client.post(f"/notes/{note_id}/update", data={"title": "Note B", "content": "beta"}, follow_redirects=True)
	assert resp.status_code == 200
	assert b"Note B" in resp.data
	assert b"beta" in resp.data

	# Delete
	resp = client.post(f"/notes/{note_id}/delete", follow_redirects=True)
	assert resp.status_code == 200
	assert b"Note B" not in resp.data