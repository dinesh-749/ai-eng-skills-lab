import logging
import os
from dotenv import load_dotenv

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger(__name__)

load_dotenv()
APP_SECRET = os.environ.get("APP_SECRET")

logger.info("Config loaded successfully.")
if not os.environ.get("DOES_NOT_EXIST"):
    logger.warning("Optional key DOES_NOT_EXIST is missing.")



try:
    MAX_RETRIES = int("three")
except ValueError as e:
    logger.error(f"Invalid MAX_RETRIES ({e}). Defaulting to 3.")
    MAX_RETRIES = 3

logger.info(f"App stayed alive! MAX_RETRIES = {MAX_RETRIES}")