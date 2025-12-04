from app.logger import logger


def handle_error(exc: Exception):
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    print(f"Error: {exc}")
