class Timer:
    def __init__(self, hours=0, minutes=0, seconds=0):
        # Initialize private instance variables for hours, minutes, and seconds
        self.__hours = hours
        self.__minutes = minutes
        self.__seconds = seconds

    def __str__(self):
        # Return the time as a string formatted as "HH:MM:SS" with leading zeros
        return f"{self.__hours:02}:{self.__minutes:02}:{self.__seconds:02}"

    def next_second(self):
        # Increment seconds by 1
        self.__seconds += 1
        # Check if seconds reached 60
        if self.__seconds == 60:
            self.__seconds = 0
            self.__minutes += 1
            # Check if minutes reached 60
            if self.__minutes == 60:
                self.__minutes = 0
                self.__hours += 1
                # Check if hours reached 24
                if self.__hours == 24:
                    self.__hours = 0

    def prev_second(self):
        # Decrement seconds by 1
        self.__seconds -= 1
        # Check if seconds went below 0
        if self.__seconds == -1:
            self.__seconds = 59
            self.__minutes -= 1
            # Check if minutes went below 0
            if self.__minutes == -1:
                self.__minutes = 59
                self.__hours -= 1
                # Check if hours went below 0
                if self.__hours == -1:
                    self.__hours = 23


# Test section
timer = Timer(23, 59, 59)
print(timer)
timer.next_second()
print(timer)
timer.prev_second()
print(timer) 