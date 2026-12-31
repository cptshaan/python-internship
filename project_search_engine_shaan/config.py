import secrets
from pathlib import Path
DATABASE = str(Path(__file__).parent / "instance" / "search_engine.db")
SECRET_KEY = secrets.token_hex(32)
PER_PAGE = 10
