class Stack:
    def __init__(self):
        # Create a private list for storing elements
        self.__stk = []

    def push(self, val):
        # Add a new element to the end of the list
        self.__stk.append(val)

    def pop(self):
        # Get the last element
        val = self.__stk[-1]
        # Delete the last element
        del self.__stk[-1]
        # Return the exctracted value
        return val

class CountingStack(Stack):
    def __init__(self):
        # Call the parent constructor to create the list
        Stack.__init__(self)
        # Initialize the counter
        self.__counter = 0

    def get_counter(self):
        # Return the current counter value
        return self.__counter

    def pop(self):
        # Call the parent method to pop the value (this might raise an error if empty)
        val = Stack.pop(self)
        # Increment the counter only if the pop was successful
        self.__counter += 1
        # Return the extracted value
        return val

# Create an object of the CountingStack class
stk = CountingStack()
# Push and pop 100 times
for i in range(100):
    stk.push(i)
    stk.pop()
# Print the final counter (should be 100)
print(stk.get_counter())
