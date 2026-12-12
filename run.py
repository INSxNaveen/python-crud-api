import click
from app import create_app, db

app = create_app()

@app.cli.command("init-db")
def init_db():
    """Create database tables."""
    with app.app_context():
        db.create_all()
    click.echo("Database tables created.")

if __name__ == "__main__":
    app.run(debug=True)
