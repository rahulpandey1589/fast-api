# # logger.py
# from loguru import logger
# import sys

# # Configure Loguru
# logger.remove()  # Remove default logger
# logger.add(sys.stdout, format="{time} | {level} | {message}", level="INFO")

# # Optional: Log to file
# logger.add("app.log", rotation="10 MB", retention="7 days", level="INFO")

# # Export logger object
# def get_logger():
#     return logger
