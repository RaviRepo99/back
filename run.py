import sys
import os
from pathlib import Path

# Add backend directory to sys.path so `import app` works regardless of CWD
ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.app import create_app


def main():
    """Run Flask development server"""
    app = create_app()
    port = int(os.environ.get('PORT', 8000))
    app.run(host='0.0.0.0', port=port, debug=True)


# Create app instance for Gunicorn (production)
app = create_app()


if __name__ == '__main__':
    main()
