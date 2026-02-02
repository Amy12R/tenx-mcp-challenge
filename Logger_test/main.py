import logging
from Logger_test.logger import setup_logger

# Set up logger
logger = setup_logger(level=logging.DEBUG, log_file="app.log")

# Example usage
logger.debug("This is a debug message")
logger.info("This is an info message")
logger.warning("This is a warning message")
logger.error("This is an error message")
logger.critical("This is a critical message")