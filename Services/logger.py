import os
from datetime import datetime
from xmlrpc.client import DateTime


class Logger:
    def __init__(self):
        self.create_log_file()

    def create_log_dir(self):

        if not os.path.isdir("logs"):
            os.mkdir("logs")


    def create_log_file(self):
        self.create_log_dir()
        with open("logs/log.txt", "w", encoding="utf-8") as file:
            file.write("")

    @staticmethod
    def log(message):
        with open("logs/log.txt", "a", encoding="utf-8") as file:
            file.write( f"{datetime.now()}  {message} \n")

