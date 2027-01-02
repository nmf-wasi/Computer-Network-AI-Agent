import logging
from pathlib import Path

LOG_DIR = Path(__file__).resolve().parents[1] / "logging"
LOG_FILE = LOG_DIR / "app.log"


def setup_logging() -> None:
    """send all logs to the log file"""
    LOG_DIR.mkdir(exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        handlers=[logging.FileHandler(LOG_FILE, encoding="utf-8")],
        force=True,
    )
