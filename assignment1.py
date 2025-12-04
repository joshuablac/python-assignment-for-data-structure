# ================================
#   LAB WORK: LINKED LIST
# ================================

# 1. Create a Node class
class Node:
    def __init__(self, data):
        self.data = data        # stores the value
        self.next = None        # pointer to the next node


# 2. Create a LinkedList class
class LinkedList:
    def __init__(self):
        self.head = None   # first node in the list

    # insert at beginning
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # insert at end
    def insert_at_end(self, data):
        new_node = Node(data)
        
        # If list is empty
        if self.head is None:
            self.head = new_node
            return
        
        # Otherwise traverse to last node
        temp = self.head
        while temp.next:
            temp = temp.next
        
        temp.next = new_node

    # delete a node by key (value)
    def delete_node(self, key):
        temp = self.head

        # If the head node itself holds the key
        if temp and temp.data == key:
            self.head = temp.next
            temp = None
            return

        # Search for the node to delete
        prev = None
        while temp and temp.data != key:
            prev = temp
            temp = temp.next

        if temp is None:
            return  # key not found

        prev.next = temp.next
        temp = None

    # Display the list
    def display_list(self):
        temp = self.head
        elements = []
        while temp:
            elements.append(str(temp.data))
            temp = temp.next
        print("Linked List:", " -> ".join(elements))


# ================================
#      TEST THE LINKED LIST
# ================================

print("=== LINKED LIST TEST ===")

ll = LinkedList()

# insert at least 5 values
ll.insert_at_end(10)
ll.insert_at_end(20)
ll.insert_at_end(30)
ll.insert_at_end(40)
ll.insert_at_end(50)

print("After inserting 5 values:")
ll.display_list()

# delete one value
ll.delete_node(30)

print("\nAfter deleting value 30:")
ll.display_list()


# ================================
# SHORT THEORY ANSWERS
# ================================

print("\n=== SHORT ANSWERS ===")

print("\n1. Difference between arrays and linked lists:")
print("- Arrays are stored in contiguous memory; linked lists are stored in separate nodes connected by pointers.")
print("- Arrays have fixed size; linked lists grow or shrink dynamically.")
print("- Arrays allow random access (arr[i]); linked lists require traversal.")

print("\n2. Time complexity of insertion in a linked list:")
print("- Insertion at beginning: O(1)")
print("- Insertion at end: O(n) unless tail pointer is used")
print("- Insertion anywhere: O(n) because you must traverse")


print("answer to no 2 below")
# Arrays are considered static because:

# Their size is fixed once created.

# In low-level terms (C, Java, Python internals), the system allocates one large contiguous block of memory.

# This block cannot grow in-place. If you “resize”, the language runtime actually:

# Allocates a new bigger block,

# Copies the old array into it,

# Frees the old memory.

# Memory must be reserved in advance.

# Even in JavaScript, where arrays feel dynamic, the underlying engine still uses fixed-sized buffers and may reallocate when the array grows too large, causing performance overhead.

# Resizing is costly (O(n)).

# Because the entire memory needs to be copied to a new location when growing.

# So arrays are “static” because they have a predetermined memory layout and resizing requires expensive operations.

# Linked lists are considered dynamic because:

# They grow and shrink at runtime, node-by-node.

# Each node is allocated separately using pointers (next).

# They don’t require contiguous memory like arrays do.

# You can add or remove elements anywhere without moving other elements.

# Memory is allocated when needed.

# Want a new element? Just create a new node and attach it.

# Memory usage increases or decreases freely as nodes are added or removed.

# Insertions and deletions don’t require shifting or copying.

# Only pointer adjustments are made (O(1) at head, O(n) if searching).

# So linked lists are “dynamic” because they:
# ✔️ allocate memory one node at a time
# ✔️ do not require contiguous space
# ✔️ can grow/shrink efficiently at runtime

# Summary (Ultra-Clear)
# Feature	Arrays (Static)	Linked Lists (Dynamic)
# Memory Allocation	Contiguous block	Separate nodes anywhere in memory
# Size	Fixed / costly to resize	Flexible, grows node by node
# Insert/Delete	Expensive (shifting)	Cheap (just pointer changes)
# Growth	Needs copying to new memory	No need for copying

