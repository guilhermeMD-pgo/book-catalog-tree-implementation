# Book Catalog Tree Implementation

This project was developed as a practical application of the **Binary Search Tree (BST)** data structure using Python. The main objective is to simulate a simple book catalog system where books can be stored, searched, and displayed efficiently through a tree-based organization.

Each book in the catalog is identified by a unique code and a title. The unique code serves as the key used by the Binary Search Tree to organize and manage the records. This approach allows the system to maintain an ordered structure automatically while providing efficient search and insertion operations.

The project is based on the Binary Search Tree implementation studied in class and was adapted to solve a real-world scenario involving library management. Instead of storing generic values, the tree stores book information, making the application more practical and easier to understand.

The system is composed of two main classes: **Node** and **Tree**. The `Node` class represents each element of the tree and stores the book code, book title, and references to its left and right child nodes. The `Tree` class manages the entire Binary Search Tree and contains the methods responsible for inserting books, searching for books, removing records, and displaying the catalog in sorted order.

When a new book is added, the program compares its code with the codes already stored in the tree. If the new code is smaller, the book is inserted into the left subtree. If the code is larger, it is inserted into the right subtree. This process ensures that the Binary Search Tree properties are maintained at all times.

One of the main advantages of using a Binary Search Tree is the ability to perform searches more efficiently than a sequential search in large collections of data. Additionally, the catalog can be displayed in ascending order by performing an in-order traversal of the tree.

This project demonstrates fundamental concepts of data structures, including hierarchical organization, recursion, searching, insertion, traversal, and data management. It serves as an educational example of how Binary Search Trees can be applied to solve practical problems while reinforcing programming and object-oriented design principles in Python.
