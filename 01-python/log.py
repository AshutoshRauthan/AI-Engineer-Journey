import logging 
# logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(name)s-%(levelname)s - %(message)s')
# logging.debug("This is a debug message")
# logging.info("This is an info message")
# logging.warning("This is a warning message")
# logging.error("This is an error message")
# logging.critical("This is a critical message")
# import helper

logger=logging.getLogger(__name__)

#create handler - like - file handler, stream handler, SMTP handler, HTTP handler, Rotating file handler, Timed rotating file handler
stream_h=logging.StreamHandler()
file_h=logging.FileHandler('file.log')

#level and the format
stream_h.setLevel(logging.DEBUG)
file_h.setLevel(logging.ERROR)

formatter=logging.Formatter('%(asctime)s - %(name)s - %(levelname)s -%(message)s')
stream_h.setFormatter(formatter)
file_h.setFormatter(formatter)

#add handler to the logger
logger.addHandler(stream_h)
logger.addHandler(file_h)

logger.warning("This is a warning")
logger.error("This is an error")

import logging.config
logging.config.fileConfig('logging.conf')
logger=logging.getLogger('logger')
logger.debug("This is a debug message")

from logging.handlers import RotatingFileHandler
