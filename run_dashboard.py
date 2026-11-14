"""Standalone launcher for the Flask dashboard only (no Discord bots).

Used by the UI redesign verification to boot the dashboard, log in as admin,
and exercise every view so the new Aurora Glass CSS can be screenshotted.
"""
import os

from dashboard.app import app

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8000))
    host = os.environ.get('HOST', '127.0.0.1')
    print(f"[dashboard] listening on {host}:{port}", flush=True)
    app.run(host=host, port=port, debug=False, use_reloader=False)
