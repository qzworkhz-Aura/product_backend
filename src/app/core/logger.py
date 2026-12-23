import logging
import sys
def setup_logger():
    logger = logging.getLogger("product_backend")
    logger.setLevel(logging.INFO)

    if logger.handlers:
        return logger

    log_format = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt= "%Y-%m-%d %H:%M:%S"
    )
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(log_format)

    #file
    file_handler = logging.FileHandler("app.log", encoding="utf-8")
    file_handler.setFormatter(log_format)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger

logger = setup_logger()