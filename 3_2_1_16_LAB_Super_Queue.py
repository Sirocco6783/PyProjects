class QueueError(Exception):
    # Create a custom exception by inheriting from the base Exception class
    pass

class Queue:
    def __init__(self):
        # Create an empty list to store the queue elements
        self.queue = []

    def put(self, elem):
        # Add a new element to the end of the queue (FIFO)
        self.queue.append(elem)

    def get(self):
        # Check if the queue is empty
        if len(self.queue) == 0:
            # Raise our custom error if someone tries to get from an empty queue
            raise QueueError
        
        # Get the first element (index 0)
        val = self.queue[0]
        # Remove the first element from the list
        del self.queue[0]
        # Return the extracted value
        return val


class SuperQueue(Queue):
    def isempty(self):
        # Return True if the queue is empty, False otherwise
        return len(self.queue) == 0


# --- Test Section ---
que = SuperQueue()
que.put(1)
que.put("dog")
que.put(False)

for i in range(4):
    # Check if the queue is empty before trying to get an element
    if not que.isempty():
        print(que.get())
    else:
        print("Queue empty")