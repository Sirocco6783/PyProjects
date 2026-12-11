class WeekDayError(Exception):
    # Custom exception for invalid day names
    pass

class Weeker:
    # Allowed days of the week
    __days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

    def __init__(self, day):
        # Check if the day is valid
        if day not in self.__days:
            raise WeekDayError
        
        # Store the day as a private attribute
        self.__day = day

    def __str__(self):
        # Return the current day as a string
        return self.__day

    def add_days(self, n):
        # Find the index of the current day
        current_index = self.__days.index(self.__day)
        # Calculate the new index using modulo arithmetic
        new_index = (current_index + n) % 7
        # Update the current day
        self.__day = self.__days[new_index]

    def subtract_days(self, n):
        # Find the index of the current day
        current_index = self.__days.index(self.__day)
        # Calculate the new index using modulo arithmetic
        new_index = (current_index - n) % 7
        # Update the current day
        self.__day = self.__days[new_index]


# Test section
try:
    weekday = Weeker('Mon')
    print(weekday)
    weekday.add_days(15)
    print(weekday)
    weekday.subtract_days(23)
    print(weekday)
    weekday = Weeker('Monday')
except WeekDayError:
    print("Sorry, I can't serve your request.")