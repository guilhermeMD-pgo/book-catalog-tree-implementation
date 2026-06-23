class Node:
    def __init__(self, code, title):
        self.left = None
        self.right = None
        self.code = code
        self.title = title


class Tree:
    def __init__(self):
        self.root = None

    def add(self, code, title, root=None):
        if self.root is None:
            self.root = Node(code, title)
            return

        if root is None:
            root = self.root

        if code > root.code:
            if root.right is None:
                root.right = Node(code, title)
            else:
                self.add(code, title, root.right)

        else:
            if root.left is None:
                root.left = Node(code, title)
            else:
                self.add(code, title, root.left)

    def search(self, code, root=None):
        if root is None:
            root = self.root

        if root is None:
            return None

        if code == root.code:
            return root

        if code < root.code:
            if root.left:
                return self.search(code, root.left)
        else:
            if root.right:
                return self.search(code, root.right)

        return None

    def printInOrder(self, root=None):
        if root is None:
            root = self.root

        if root:
            if root.left:
                self.printInOrder(root.left)

            print(f"{root.code} - {root.title}")

            if root.right:
                self.printInOrder(root.right)


library = Tree()

while True:
    print("\n=== LIBRARY CATALOG ===")
    print("1 - Add Book")
    print("2 - Search Book")
    print("3 - Show Catalog")
    print("0 - Exit")

    option = input("Choose an option: ")

    if option == "1":
        code = int(input("Book code: "))
        title = input("Book title: ")

        library.add(code, title)
        print("Book added successfully!")

    elif option == "2":
        code = int(input("Book code: "))

        book = library.search(code)

        if book:
            print(f"Book found: {book.title}")
        else:
            print("Book not found.")

    elif option == "3":
        print("\n=== CATALOG IN ORDER ===")
        library.printInOrder()

    elif option == "0":
        print("Program closed.")
        break

    else:
        print("Invalid option.")