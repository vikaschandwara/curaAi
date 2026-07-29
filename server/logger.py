# import logging

# def setup_logger(name="MedicalAssistant"):
#     logger=logging.getLogger(name)
#     logger.setLevel(logging.DEBUG)

#     ch=logging.StreamHandler()
#     ch.setLevel(logging.DEBUG)


#     formatter=logging.Formatter("[%(asctime)s] [%(levelname)s] --- [%(message)s]")
#     ch.setFormatter(formatter)

#     if not logger.hasHandlers():
#         logger.addHandler(ch)

#     return logger



# logger=setup_logger()

# logger.info("RAG prcoess started")
# logger.debug("Bebugging")
# logger.error("Failed to load")
# logger.critical("Critical message")





















"""
=========================================================
                Application Logger
=========================================================

This module configures the global logger used throughout
the Medical Assistant backend.

Responsibilities
----------------
1. Configure application-wide logging.
2. Provide a reusable logger instance.
3. Standardize log formatting across all modules.

Usage
-----
from logger import logger

logger.info("Application started.")
logger.error("Something went wrong.")
"""

import logging


def setup_logger(name: str = "MedicalAssistant") -> logging.Logger:
    """
    Configure and return the application's logger.

    Parameters
    ----------
    name : str, optional
        Name of the logger instance.

    Returns
    -------
    logging.Logger
        Configured logger.
    """

    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # Create a console handler for terminal output.
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.DEBUG)

    # Standard log format.
    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] [%(name)s] --- %(message)s"
    )

    console_handler.setFormatter(formatter)

    # Prevent duplicate handlers when the application reloads
    # (for example, during development with auto-reload).
    if not logger.hasHandlers():
        logger.addHandler(console_handler)

    return logger


# Global logger instance used throughout the application.
logger = setup_logger()