class StackArray:
    def __init__(self, size):
        self.size = size
        self.stack = [None] * size
        self.top = -1

    def is_empty(self):
        return self.top == -1

    def is_full(self):
        return self.top == self.size - 1

    def push(self, item):
        if self.is_full():
            print("Stack Overflow")
            return
        self.top += 1
        self.stack[self.top] = item
        print(f"{item} pushed into stack")

    def pop(self):
        if self.is_empty():
            print("Stack Underflow")
            return None
        item = self.stack[self.top]
        self.top -= 1
        return item

    def peek(self):
        if self.is_empty():
            print("Stack is empty")
            return None
        return self.stack[self.top]

    def display(self):
        if self.is_empty():
            print("Stack is empty")
        else:
            print("Stack elements:", self.stack[:self.top + 1])


# -------- User Input Section --------
size = int(input("Enter stack size: "))
s = StackArray(size)

while True:
    print("\nChoose operation:")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        item = int(input("Enter element to push: "))
        s.push(item)

    elif choice == 2:
        result = s.pop()
        if result is not None:
            print("Popped element:", result)

    elif choice == 3:
        result = s.peek()
        if result is not None:
            print("Top element:", result)

    elif choice == 4:
        s.display()

    elif choice == 5:
        print("Exiting program...")
        break

    else:
        print("Invalid choice, try again!")