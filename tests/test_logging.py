
from src.logger import get_logger


logger = get_logger("data_validation")

logger.info("Application started successfully.")
logger.warning("Sample warning message.")
logger.error("Sample error message.")

print("Logging test completed.")
