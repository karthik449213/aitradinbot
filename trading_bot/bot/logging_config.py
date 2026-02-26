import logging


def configure_logging(log_file: str = "trading_bot.log"):
    """Set up basic logging to a file and stdout."""
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    fmt = "%(asctime)s %(levelname)s [%(name)s] %(message)s"
    formatter = logging.Formatter(fmt)

    fh = logging.FileHandler(log_file)
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(formatter)
    logger.addHandler(fh)

    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)
    ch.setFormatter(formatter)
    logger.addHandler(ch)
