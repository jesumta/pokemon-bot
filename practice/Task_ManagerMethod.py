class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def current_tasks(self):
        temp = self.head
        x = 1

        if temp:
            x = 1
            print("\n------Current Tasks------\n")

            while temp is not None:
                print(f"{x}. {temp.value}")
                temp = temp.next
                x += 1

            print("\n-------------------------\n")
        
        else:
            print("\n------Current Tasks------\n")
            print("No Tasks at the moment")
            print("\n-------------------------\n")

        

    def append_task(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node

        else:
            self.tail.next = new_node
            self.tail = new_node

        self.length += 1
        return True
    
    def get_task(self, index):
        if index < 0 or index >= self.length:
            return None
        
        else:
            temp = self.head
            for _ in range(index):
                temp = temp.next
            return temp


    
    def pop_task(self):
        if self.length == 0:
            return None
        
        temp = self.head
        pre = self.head

        while (temp.next):
            pre = temp 
            temp = temp.next

        self.tail = pre
        self.tail.next = None
        self.length -= 1

        if self.length == 0:
            self.head = None
            self.tail = None
        return temp
    
    def pop_first_task(self):
        if self.length == 0:
            return None
        
        temp = self.head
        self.head = self.head.next
        temp.next = None
        self.length -= 1

        if self.length == 0:
            self.head = None
            self.tail = None
        return temp
            
    def remove_task(self, index):
        if index < 0 or index >= self.length:
            return None
        
        if index == 0:
            return self.pop_first_task()
        
        if index == self.length:
            return self.pop_task()
        
        else:
            pre = self.get_task(index - 1)
            temp = pre.next
            pre.next = temp.next
            temp.next = None
            self.length -= 1
            return temp