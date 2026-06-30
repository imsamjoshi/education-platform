Single-database configuration for Flask.

This directory is managed by Flask-Migrate (Alembic). After cloning the
repository, generate the initial migration with:

    flask db init        # only if migrations/versions does not exist yet
    flask db migrate -m "Initial migration"
    flask db upgrade

The `versions/` subfolder (created by `flask db init`) will contain the
auto-generated migration scripts and is intentionally not pre-populated
here, since migration scripts must be generated against your actual
models at setup time.
