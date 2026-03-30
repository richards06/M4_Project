from linked_list import SinglyLinkedList

lst = SinglyLinkedList()

lst.insert_end(5)
lst.insert_end(8)
lst.insert_end(3)

print("List:", lst)
print("Removed:", lst.remove_front())
print("List:", lst)