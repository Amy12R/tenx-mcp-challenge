import logging
import sys

def setup_logger(name: str = "app_logger", level: int = logging.INFO, log_file: str = None) -> logging.Logger:
    """
    Sets up a simple logger that outputs to console and optionally to a file.
    
    Args:
        name: Logger name.
        level: Logging level (e.g., logging.DEBUG, logging.INFO).
        log_file: Optional file path to log to.
    
    Returns:
        Configured logger instance.
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Avoid duplicate handlers
    if logger.hasHandlers():
        logger.handlers.clear()
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(level)
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # File handler if specified
    if log_file:
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    return logger