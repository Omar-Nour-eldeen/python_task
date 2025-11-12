class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return self.items == []
    
    def push(self, item):
        self.items.append(item)
        
    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    def size(self):
        return len(self.items)
        


stack = Stack()     
while True:
    print("\n----------------List of operations:-----------------\n")
    print("1 - Push")
    print("2 - Pop")
    print("3 - Peek")
    print("4 - Size")
    print("5 - Exit")
    choice = int(input("\nEnter your choice: "))
    if choice == 1:
        item = input("Enter the item to push: ")
        stack.push(item)
        print(f"{item} pushed to stack.")
    elif choice == 2:
        if stack.is_empty():
            print("Stack is empty.")
        else:
            print(f"Popped item: {stack.pop()}")
    elif choice == 3:
        if stack.is_empty():
            print("Stack is empty.")
        else:
            print(f"Popped item: {stack.peek()}")
    elif choice == 4:
        print(f"Stack size: {stack.size()}")
    elif choice == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")