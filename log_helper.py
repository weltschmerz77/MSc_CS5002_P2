import time
import sys

#!/usr/bin/env python
class simple_log:
    ''' This is a helper module to enable log in messages for all levels except DEBUG'''
    def __init__(self, file=None,clear_interval=1800):
        self.file = file
        self.clear_interval = clear_interval
        self.last_clear_time = time.time()
        
    # Defining how the log messages are going to be shown in the txt file
    # Also setting up a time limit to clear logs periodically in case the log book is overloaded with information
    def logg(self,level,message):
        current_time = time.time()
        if current_time - self.last_clear_time >= self.clear_interval:
            self.clear_log()
            self.last_clear_time = current_time
        # formatting how the timestamp is going to look like in the actual log book
        tmstamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        message = f"[{tmstamp}] [{level}] {message}\n"
        # If a file is specified, log into the file, otherwise the logs will be just illustrated in terminal
        if self.file:
            with open(self.file, 'a') as f:
                f.write(message)
        else:
        # if no file is specified the logs will be saved to stdout which is terminal
            sys.stdout.write(message)
            
    # Defining basic logging functions
    def info(self,message):
        self.logg('INFO',message)

    def warning(self,message):
        self.logg('WARNING',message)

    def error(self,message):
        self.logg('ERROR',message)
        
    # Clears the file, this function will be called above in logg function where i manually check if it's time to clear logs
    def clear_log(self):
        if self.file:
            with open(self.file, 'w') as f:
                # use truncate function to clear the file
                f.truncate()
                print(f'Half an hour have passed, Log file "{self.file}" has been cleared.')



