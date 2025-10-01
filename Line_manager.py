class BookingSystem:
    def __init__(self,capacity,tickets):
        self.queue = [None] * capacity
        self.capacity = capacity
        self.tickets = int(tickets)
        self.front = 0
        self.rear = 0
        self.size = 0
    
    def enqueue(self,customer):
        if self.size == self.capacity:
            return False
        self.queue[self.rear] = customer
        self.rear = (self.rear + 1) % self.capacity
        self.size += 1
        return True
    
    def dequeue(self):
        if self.size == 0:
            print("Line is Empty")
            return 
        if not self.tickets:
            print("Tickets are sold")
            return
        customer = self.queue[self.front]
        self.queue[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        self.tickets -= 1
        return customer
    
    def display_line(self):
        if self.size == 0:
            print("line is empty")
            return
        idx = self.front
        counter = 0
        while counter < self.size:
            print(self.queue[idx],end=" -> ")
            idx = (idx + 1) % self.capacity
            counter += 1
        print("End of Line")
    
    def peek(self):
        if self.size == 0 :
            return print("no customers waiting")
        return self.queue[self.front]
    
    def ticketsLeft(self):
        return self.tickets
    
