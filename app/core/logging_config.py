"""
Logging Configuration Module

This module provides a centralized logging configuration for the application.
It sets up structured logging with:
- Rotating file handlers (prevents disk space issues)
- Console handlers for development
- Different formatters for file and console output
- Multiple log levels for different components
- Automatic log rotation when files reach size limits

Usage:
    from app.core.logging_config import get_logger
    
    logger = get_logger(__name__)
    logger.info("Application started")
    logger.error("Something went wrong", exc_info=True)
"""

import logging
import logging.handlers
import sys
from pathlib import Path
from typing import Optional


def setup_logging(
    log_level: str = "INFO",
    log_file: str = "logs/app.log",
    max_bytes: int = 10485760,  # 10MB
    backup_count: int = 5,
    log_format: Optional[str] = None
) -> None:
    """
    Configure logging for the entire application.
    
    Sets up both file and console handlers with rotating file management.
    
    Args:
        log_level: Minimum log level to capture (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Path to the log file
        max_bytes: Maximum size of each log file before rotation (default 10MB)
        backup_count: Number of backup log files to keep (default 5)
        log_format: Custom log format string (optional)
    """
    # Create logs directory if it doesn't exist
    log_path = Path(log_file)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Define log format
    if log_format is None:
        log_format = (
            "%(asctime)s - %(name)s - %(levelname)s - "
            "[%(filename)s:%(lineno)d] - %(message)s"
        )
    
    # Console format (simpler for readability)
    console_format = "%(asctime)s - %(levelname)s - %(message)s"
    
    # Create formatters
    file_formatter = logging.Formatter(log_format)
    console_formatter = logging.Formatter(console_format)
    
    # Get root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, log_level.upper()))
    
    # Remove existing handlers to avoid duplicates
    root_logger.handlers.clear()
    
    # File Handler with Rotation
    file_handler = logging.handlers.RotatingFileHandler(
        filename=log_file,
        maxBytes=max_bytes,
        backupCount=backup_count,
        encoding='utf-8'
    )
    file_handler.setLevel(getattr(logging, log_level.upper()))
    file_handler.setFormatter(file_formatter)
    root_logger.addHandler(file_handler)
    
    # Console Handler (stdout)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(getattr(logging, log_level.upper()))
    console_handler.setFormatter(console_formatter)
    root_logger.addHandler(console_handler)
    
    # Suppress overly verbose third-party loggers
    logging.getLogger("urllib3").setLevel(logging.WARNING)
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
    logging.getLogger("passlib").setLevel(logging.WARNING)
    
    # Log the logging configuration
    root_logger.info(f"Logging configured: level={log_level}, file={log_file}")


def get_logger(name: str) -> logging.Logger:
    """
    Get a logger instance for a specific module.
    
    Args:
        name: Name of the logger (typically __name__ from the calling module)
        
    Returns:
        logging.Logger: Configured logger instance
        
    Example:
        logger = get_logger(__name__)
        logger.info("User authenticated successfully")
    """
    return logging.getLogger(name)


def log_request_info(
    logger: logging.Logger,
    method: str,
    path: str,
    user_id: Optional[str] = None,
    status_code: Optional[int] = None,
    **kwargs
) -> None:
    """
    Helper function to log HTTP request information in a structured format.
    
    Args:
        logger: Logger instance
        method: HTTP method (GET, POST, etc.)
        path: Request path
        user_id: Authenticated user ID (if available)
        status_code: Response status code (if available)
        **kwargs: Additional context to log
    """
    log_message = f"{method} {path}"
    if user_id:
        log_message += f" [user={user_id}]"
    if status_code:
        log_message += f" [{status_code}]"
    
    # Add any extra context
    if kwargs:
        extra_info = ", ".join(f"{k}={v}" for k, v in kwargs.items())
        log_message += f" ({extra_info})"
    
    if status_code and status_code >= 400:
        logger.warning(log_message)
    else:
        logger.info(log_message)


def log_exception(
    logger: logging.Logger,
    message: str,
    exc: Exception,
    **context
) -> None:
    """
    Helper function to log exceptions with context.
    
    Args:
        logger: Logger instance
        message: Description of what was being attempted
        exc: The exception that occurred
        **context: Additional context information
    """
    context_str = ", ".join(f"{k}={v}" for k, v in context.items())
    full_message = f"{message}: {str(exc)}"
    if context_str:
        full_message += f" ({context_str})"
    
    logger.error(full_message, exc_info=True)
