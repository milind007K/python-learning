#Logging is used to record messages about a program’s execution : It helps in debugging, monitoring, and tracking errors.

#1.Basic Logging
import logging
logging.warning("This is a warning message")

#2.Logging to a file
logging.basicConfig(filename='app.log' , level=logging.DEBUG)    #This will create a file app.log and store logs inside it.
logging.debug("Debug message")
logging.info("Info Message")
logging.warning("Warning message")

#3.Logging Levels
#Logging has different levels of importance:

# Level	       |         Description
# -------------------------------------------
# DEBUG	       |      Detailed information
# INFO	       |      General information
# WARNING	   |      Something unexpected
# ERROR	       |      Serious problem
# CRITICAL     |      	Very serious error



#4.Logging Advanced - Loggers, Handlers, and Formatters
# The Python logging module can be customized using three main components:

# Logger → creates log messages
# Handler → decides where logs go (file, console, etc.)
# Formatter → defines how logs look


#5.Logger
import logging

logger = logging.getLogger("my_logger")
logger.setLevel(logging.DEBUG)

#6.handler
#File Handler (logs to file)
file_handler = logging.FileHandler("app.log")
file_handler.setLevel(logging.ERROR)

#Stream Handler (logs to console)
stream_handler = logging.StreamHandler()
stream_handler.setLevel(logging.DEBUG)

#7.formatter
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')