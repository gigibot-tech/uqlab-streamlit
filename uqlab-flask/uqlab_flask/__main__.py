"""Entry point for running the Flask UI with ``python -m uqlab_flask``."""

from __future__ import annotations

from uqlab_flask.app import create_app

if __name__ == "__main__":
    # use_reloader=False — watchdog reload kills in-flight training threads mid-sweep.
    create_app().run(debug=True, use_reloader=False, port=5001)
