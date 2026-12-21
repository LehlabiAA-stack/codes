

import argparse
import sqlite3
from datetime import date

DB_PATH = "applications.db"
STATUSES = ("Saved", "Applied", "Interview", "Offer", "Rejected", "Withdrawn")


def connect():
	db = sqlite3.connect(DB_PATH)
	db.row_factory = sqlite3.Row
	db.execute("""CREATE TABLE IF NOT EXISTS applications (
		id INTEGER PRIMARY KEY AUTOINCREMENT,
		company TEXT NOT NULL,
		role TEXT NOT NULL,
		status TEXT NOT NULL DEFAULT 'Applied',
		date_applied TEXT NOT NULL,
		url TEXT NOT NULL DEFAULT '',
		notes TEXT NOT NULL DEFAULT ''
	)""")
	return db


def add(args):
	with connect() as db:
		cursor = db.execute(
			"INSERT INTO applications (company, role, status, date_applied, url, notes) VALUES (?, ?, ?, ?, ?, ?)",
			(args.company, args.role, args.status, args.date or date.today().isoformat(), args.url, args.notes),
		)
	print(f"Added application #{cursor.lastrowid}: {args.company} — {args.role}")


def list_applications(args):
	with connect() as db:
		rows = db.execute(
			"SELECT * FROM applications WHERE (? = '' OR status = ?) ORDER BY date_applied DESC, id DESC",
			(args.status or "", args.status or ""),
		).fetchall()
	if not rows:
		print("No applications found.")
		return
	for row in rows:
		print(f"#{row['id']} | {row['date_applied']} | {row['status']} | {row['company']} — {row['role']}")
		if row["url"]:
			print(f"    URL: {row['url']}")
		if row["notes"]:
			print(f"    Notes: {row['notes']}")


def update(args):
	fields = {key: value for key, value in {
		"status": args.status, "notes": args.notes, "url": args.url,
		"date_applied": args.date,
	}.items() if value is not None}
	if not fields:
		raise SystemExit("Provide at least one field to update.")
	assignments = ", ".join(f"{key} = ?" for key in fields)
	with connect() as db:
		cursor = db.execute(
			f"UPDATE applications SET {assignments} WHERE id = ?",
			(*fields.values(), args.id),
		)
	print("Application updated." if cursor.rowcount else f"No application found with ID {args.id}.")


def delete(args):
	with connect() as db:
		cursor = db.execute("DELETE FROM applications WHERE id = ?", (args.id,))
	print("Application deleted." if cursor.rowcount else f"No application found with ID {args.id}.")


def main():
	parser = argparse.ArgumentParser(description="Track job applications from the command line.")
	commands = parser.add_subparsers(dest="command", required=True)

	p = commands.add_parser("add", help="Add an application")
	p.add_argument("company")
	p.add_argument("role")
	p.add_argument("--status", choices=STATUSES, default="Applied")
	p.add_argument("--date", help="Application date (YYYY-MM-DD)")
	p.add_argument("--url", default="")
	p.add_argument("--notes", default="")
	p.set_defaults(func=add)

	p = commands.add_parser("list", help="List applications")
	p.add_argument("--status", choices=STATUSES)
	p.set_defaults(func=list_applications)

	p = commands.add_parser("update", help="Update an application")
	p.add_argument("id", type=int)
	p.add_argument("--status", choices=STATUSES)
	p.add_argument("--date", help="Application date (YYYY-MM-DD)")
	p.add_argument("--url")
	p.add_argument("--notes")
	p.set_defaults(func=update)

	p = commands.add_parser("delete", help="Delete an application")
	p.add_argument("id", type=int)
	p.set_defaults(func=delete)

	args = parser.parse_args()
	args.func(args)


if __name__ == "__main__":
	main()
