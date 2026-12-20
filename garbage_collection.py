
import gc

class Student:
    def __init__(self, name):
        self.name = name
        print(f"Object created: {self.name}")

    def __del__(self):
        print(f"Object destroyed: {self.name}")


# Automatic Garbage Collection
print("\n--- Automatic Garbage Collection ---")

student1 = Student("Arya")
student2 = Student("Rahul")

del student1
del student2

print("\n--- Manual Garbage Collection ---")

# Creating circular references
class Node:
    def __init__(self, name):
        self.name = name
        self.ref = None

node1 = Node("Node 1")
node2 = Node("Node 2")

# Creating a reference cycle
node1.ref = node2
node2.ref = node1

# Removing external references
del node1
del node2

print("Garbage collection started manually")

# Manually trigger garbage collection
collected = gc.collect()

print("Garbage collected objects:", collected)

# Display garbage collector status
print("\n--- Garbage Collector Status ---")
print("Garbage collector enabled:", gc.isenabled())
print("Garbage collector counts:", gc.get_count())
