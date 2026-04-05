class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    def print_list(self):
        temp = self.head

        while temp is not None:
            print(temp.value)
            temp = temp.next

    def append(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node

        else:
            self.tail.next = new_node
            self.tail = new_node
        
        self.length += 1
        return True
    
    def middle_node(self):
        slow = self.head
        fast = self.head

        while fast and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        return slow
    
    def has_loop(self):
        slow = self.head
        fast = self.head

        while fast and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True
        return False
    
    def remove_duplicate(self):
        current = self.head
        runner = self.head

        while runner and runner.next is not None:
            if runner.next == current:
                runner.next = None
            
            else:
                runner.next = runner.next.next
    

new = LinkedList(10)

new.append(20)
new.append(30)
new.append(20)

new.remove_duplicate()

new.print_list()

