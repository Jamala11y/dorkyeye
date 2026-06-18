"""
Logging configuration for DorkEye
"""

import logging
import os
from datetime import datetime
from pathlib import Path


def setup_logger(name, log_dir="logs"):
    """Setup logger with file and console handlers"""
    # Create logs directory if it doesn't exist
    Path(log_dir).mkdir(exist_ok=True)
    
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    
    # Log file path
    log_file = os.path.join(log_dir, f"dorkeye_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")
    
    # File handler
    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(logging.DEBUG)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    
    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger


# Create global logger
logger = setup_logger("DorkEye")
