@app.post("/events/<int:event_id>/register")
def register(event_id):
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    local_part, _, domain = email.partition("@")
    if (
        not name
        or len(name) > 100
        or len(email) > 254
        or email.count("@") != 1
        or not local_part
        or "." not in domain
        or not all(domain.split("."))
        or any(character.isspace() for character in email)
    ):
        flash("Enter your name and a valid email.", "error")
        return redirect(url_for("event_details", event_id=event_id))

    with db() as conn:
        # Lock event row: simultaneous requests cannot exceed capacity.
        event = conn.execute("SELECT * FROM events WHERE id=%s FOR UPDATE", (event_id,)).fetchone()
        if not event or not event["is_public"]:
            abort(404)
        if event["date"] < datetime.now():
            flash("This event has already started.", "error")
        elif conn.execute("""SELECT 1 FROM registrations WHERE event_id=%s
                             AND LOWER(participant_email)=%s AND status='active'""",
                          (event_id, email)).fetchone():
            flash("This email is already registered.", "error")
        else:
            count = conn.execute("""SELECT COUNT(*) AS total FROM registrations
                                  WHERE event_id=%s AND status='active'""", (event_id,)).fetchone()["total"]
            if count >= event["capacity"]:
                flash("This event is full.", "error")
            else:
                conn.execute("""INSERT INTO registrations (event_id, participant_name, participant_email)
                                VALUES (%s, %s, %s)""", (event_id, name, email))
                flash("Registration successful!", "success")
    return redirect(url_for("event_details", event_id=event_id))
