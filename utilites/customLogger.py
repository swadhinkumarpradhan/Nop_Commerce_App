import logging
import os

class LogGen:

    @staticmethod
    def loggen():

        # Ensure logs folder exists
        os.makedirs("logs", exist_ok=True)

        logger = logging.getLogger("NopCommerceLogger")

        # VERY IMPORTANT: prevent duplicate logs in pytest
        if logger.hasHandlers():
            logger.handlers.clear()

        logger.setLevel(logging.INFO)

        file_handler = logging.FileHandler("logs/automation.log", mode="a")

        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s",
            datefmt="%m/%d/%Y %I:%M:%S %p"
        )

        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

        return logger