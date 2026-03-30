from linked_list import SinglyLinkedList, Node

class SplitEvensOdds(SinglyLinkedList):
    def split(self):
        if self.is_empty():
            raise Exception("List is empty; cannot split.")
        
        evens = SinglyLinkedList()
        odds = SinglyLinkedList()
        
        current = self.head
        self.head = None
        
        while current is not None:
            next_node = current.next
            current.next = None
            
            if current.data % 2 == 0:
                if evens.is_empty():
                    evens.head = current
                else:
                    tail = evens.head
                    while tail.next is not None:
                        tail = tail.next
                    tail.next = current
            else:
                if odds.is_empty():
                    odds.head = current
                else:
                    tail = odds.head
                    while tail.next is not None:
                        tail = tail.next
                    tail.next = current
                    
            current = next_node
            
        return evens, odds