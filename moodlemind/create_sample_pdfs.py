"""Script to create sample PDF files for MoodleMind MVP demo.

Creates 5 PDF files with realistic CS101 course content.
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from pathlib import Path


def create_pdf_1_data_structures():
    """Create PDF 1: Introduction to Data Structures"""
    output_path = Path("data/courses/cs101/01_Data_Structures_Intro.pdf")
    
    doc = SimpleDocTemplate(str(output_path), pagesize=letter)
    story = []
    styles = getSampleStyleSheet()
    
    # Title
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor='darkblue',
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    story.append(Paragraph("Introduction to Data Structures", title_style))
    story.append(Spacer(1, 0.2*inch))
    
    # Content
    content = [
        ("What are Data Structures?", """
        Data structures are specialized formats for organizing, processing, retrieving, 
        and storing data. They are fundamental to computer science and enable efficient 
        algorithms. The choice of data structure directly impacts the performance of 
        your program.
        """),
        
        ("Arrays", """
        Arrays are the simplest data structure, storing elements in contiguous memory 
        locations. They provide O(1) access time but have fixed size in most languages. 
        Arrays are ideal when you know the size of your data in advance and need fast 
        random access.
        
        Key operations:
        - Access: O(1)
        - Search: O(n)
        - Insertion: O(n)
        - Deletion: O(n)
        """),
        
        ("Linked Lists", """
        Linked lists consist of nodes where each node contains data and a reference to 
        the next node. Unlike arrays, linked lists can grow dynamically and insertion/deletion 
        at known positions is O(1). However, random access requires O(n) time.
        
        Types of linked lists:
        - Singly linked list: Each node points to the next node
        - Doubly linked list: Each node points to both next and previous nodes
        - Circular linked list: Last node points back to the first node
        """),
        
        ("Stacks", """
        A stack is a Last-In-First-Out (LIFO) data structure. Think of it like a stack 
        of plates - you can only add or remove from the top. Stacks are used in function 
        call management, expression evaluation, and backtracking algorithms.
        
        Core operations:
        - Push: Add element to top - O(1)
        - Pop: Remove element from top - O(1)
        - Peek: View top element without removing - O(1)
        """),
    ]
    
    for heading, text in content:
        story.append(Paragraph(heading, styles['Heading2']))
        story.append(Spacer(1, 0.1*inch))
        story.append(Paragraph(text.strip(), styles['BodyText']))
        story.append(Spacer(1, 0.2*inch))
    
    doc.build(story)
    print(f"Created: {output_path}")


def create_pdf_2_algorithms():
    """Create PDF 2: Algorithm Analysis"""
    output_path = Path("data/courses/cs101/02_Algorithm_Analysis.pdf")
    
    doc = SimpleDocTemplate(str(output_path), pagesize=letter)
    story = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor='darkblue',
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    story.append(Paragraph("Algorithm Analysis and Big-O Notation", title_style))
    story.append(Spacer(1, 0.2*inch))
    
    content = [
        ("Why Analyze Algorithms?", """
        Algorithm analysis helps us understand the efficiency of our code before 
        implementation. We measure efficiency in terms of time complexity (how long 
        it takes) and space complexity (how much memory it uses). This allows us to 
        compare different approaches and choose the best one.
        """),
        
        ("Big-O Notation", """
        Big-O notation describes the upper bound of an algorithm's growth rate. It 
        tells us how the runtime or space requirements grow as the input size increases.
        
        Common complexities (from best to worst):
        - O(1): Constant time - doesn't depend on input size
        - O(log n): Logarithmic - divides problem in half each step
        - O(n): Linear - processes each element once
        - O(n log n): Linearithmic - efficient sorting algorithms
        - O(n²): Quadratic - nested loops over input
        - O(2ⁿ): Exponential - very slow, avoid if possible
        """),
        
        ("Analyzing Loops", """
        To analyze time complexity, count how many times operations execute:
        
        Single loop over n elements: O(n)
        Nested loops over n elements: O(n²)
        Loop that divides n by 2 each iteration: O(log n)
        
        Example: Binary search divides the search space in half each time, 
        giving O(log n) complexity. Linear search checks each element, giving O(n).
        """),
        
        ("Best, Average, and Worst Case", """
        Algorithms can have different performance depending on the input:
        
        - Best case: The input that makes the algorithm run fastest
        - Average case: Expected performance on typical inputs
        - Worst case: The input that makes the algorithm run slowest
        
        We typically focus on worst-case analysis because it guarantees performance 
        bounds. For example, quicksort has O(n log n) average case but O(n²) worst case.
        """),
    ]
    
    for heading, text in content:
        story.append(Paragraph(heading, styles['Heading2']))
        story.append(Spacer(1, 0.1*inch))
        story.append(Paragraph(text.strip(), styles['BodyText']))
        story.append(Spacer(1, 0.2*inch))
    
    doc.build(story)
    print(f"Created: {output_path}")


def create_pdf_3_sorting():
    """Create PDF 3: Sorting Algorithms"""
    output_path = Path("data/courses/cs101/03_Sorting_Algorithms.pdf")
    
    doc = SimpleDocTemplate(str(output_path), pagesize=letter)
    story = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor='darkblue',
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    story.append(Paragraph("Sorting Algorithms", title_style))
    story.append(Spacer(1, 0.2*inch))
    
    content = [
        ("Introduction to Sorting", """
        Sorting is one of the most fundamental operations in computer science. 
        Efficient sorting enables faster searching, better data organization, and 
        improved algorithm performance. Different sorting algorithms have different 
        trade-offs in terms of time complexity, space complexity, and stability.
        """),
        
        ("Bubble Sort", """
        Bubble sort repeatedly steps through the list, compares adjacent elements, 
        and swaps them if they're in the wrong order. The algorithm gets its name 
        because smaller elements "bubble" to the top of the list.
        
        Time Complexity: O(n²)
        Space Complexity: O(1)
        Stable: Yes
        
        Bubble sort is simple but inefficient for large datasets. It's mainly used 
        for educational purposes or when the list is nearly sorted.
        """),
        
        ("Merge Sort", """
        Merge sort is a divide-and-conquer algorithm that divides the array into 
        halves, recursively sorts them, and then merges the sorted halves. It's 
        one of the most efficient general-purpose sorting algorithms.
        
        Time Complexity: O(n log n) in all cases
        Space Complexity: O(n)
        Stable: Yes
        
        Merge sort guarantees O(n log n) performance but requires extra space for 
        merging. It's excellent for sorting linked lists and external sorting.
        """),
        
        ("Quick Sort", """
        Quick sort selects a 'pivot' element and partitions the array so that 
        elements smaller than the pivot come before it and larger elements come 
        after. It then recursively sorts the partitions.
        
        Time Complexity: O(n log n) average, O(n²) worst case
        Space Complexity: O(log n)
        Stable: No (typically)
        
        Quick sort is often the fastest in practice due to good cache performance 
        and low overhead. The worst case occurs with poor pivot selection, but 
        randomization helps avoid this.
        """),
        
        ("Choosing a Sorting Algorithm", """
        Selection criteria:
        - Small datasets (n < 50): Insertion sort
        - General purpose: Quick sort or merge sort
        - Guaranteed O(n log n): Merge sort or heap sort
        - Nearly sorted data: Insertion sort
        - Stability required: Merge sort
        - Memory constrained: Heap sort or quick sort
        """),
    ]
    
    for heading, text in content:
        story.append(Paragraph(heading, styles['Heading2']))
        story.append(Spacer(1, 0.1*inch))
        story.append(Paragraph(text.strip(), styles['BodyText']))
        story.append(Spacer(1, 0.2*inch))
    
    doc.build(story)
    print(f"Created: {output_path}")


def create_pdf_4_trees():
    """Create PDF 4: Trees and Binary Search Trees"""
    output_path = Path("data/courses/cs101/04_Trees_BST.pdf")
    
    doc = SimpleDocTemplate(str(output_path), pagesize=letter)
    story = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor='darkblue',
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    story.append(Paragraph("Trees and Binary Search Trees", title_style))
    story.append(Spacer(1, 0.2*inch))
    
    content = [
        ("Tree Basics", """
        A tree is a hierarchical data structure consisting of nodes connected by edges. 
        Each tree has a root node, and every node has zero or more child nodes. Trees 
        are used to represent hierarchical relationships like file systems, organization 
        charts, and HTML DOM.
        
        Key terminology:
        - Root: The topmost node
        - Parent: A node with children
        - Child: A node descended from another node
        - Leaf: A node with no children
        - Height: Length of longest path from root to leaf
        - Depth: Length of path from root to a specific node
        """),
        
        ("Binary Trees", """
        A binary tree is a tree where each node has at most two children, referred to 
        as left child and right child. Binary trees are the foundation for many 
        important data structures and algorithms.
        
        Types of binary trees:
        - Full binary tree: Every node has 0 or 2 children
        - Complete binary tree: All levels filled except possibly the last
        - Perfect binary tree: All internal nodes have 2 children, all leaves at same level
        """),
        
        ("Binary Search Trees (BST)", """
        A binary search tree is a binary tree with an ordering property: for each node, 
        all values in the left subtree are less than the node's value, and all values 
        in the right subtree are greater. This property enables efficient searching.
        
        Operations:
        - Search: O(log n) average, O(n) worst case
        - Insert: O(log n) average, O(n) worst case
        - Delete: O(log n) average, O(n) worst case
        
        The worst case occurs when the tree becomes unbalanced (essentially a linked list). 
        Balanced BSTs like AVL trees and Red-Black trees guarantee O(log n) operations.
        """),
        
        ("Tree Traversals", """
        Tree traversal is the process of visiting all nodes in a tree. Common traversal 
        methods:
        
        - Inorder (Left, Root, Right): Visits nodes in sorted order for BST
        - Preorder (Root, Left, Right): Used for creating a copy of the tree
        - Postorder (Left, Right, Root): Used for deleting the tree
        - Level-order: Visits nodes level by level (uses queue)
        
        Inorder traversal of a BST produces values in ascending order, which is useful 
        for sorting and range queries.
        """),
    ]
    
    for heading, text in content:
        story.append(Paragraph(heading, styles['Heading2']))
        story.append(Spacer(1, 0.1*inch))
        story.append(Paragraph(text.strip(), styles['BodyText']))
        story.append(Spacer(1, 0.2*inch))
    
    doc.build(story)
    print(f"Created: {output_path}")


def create_pdf_5_graphs():
    """Create PDF 5: Graph Algorithms"""
    output_path = Path("data/courses/cs101/05_Graph_Algorithms.pdf")
    
    doc = SimpleDocTemplate(str(output_path), pagesize=letter)
    story = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor='darkblue',
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    story.append(Paragraph("Graph Algorithms", title_style))
    story.append(Spacer(1, 0.2*inch))
    
    content = [
        ("Introduction to Graphs", """
        A graph is a collection of vertices (nodes) connected by edges. Graphs model 
        relationships and connections in many real-world scenarios: social networks, 
        road maps, computer networks, and dependency relationships.
        
        Graph types:
        - Directed vs Undirected: Edges have direction or not
        - Weighted vs Unweighted: Edges have associated costs or not
        - Cyclic vs Acyclic: Contains cycles or not
        - Connected vs Disconnected: All vertices reachable or not
        """),
        
        ("Graph Representations", """
        Two main ways to represent graphs in code:
        
        1. Adjacency Matrix: 2D array where matrix[i][j] indicates edge from i to j
           - Space: O(V²)
           - Edge lookup: O(1)
           - Good for dense graphs
        
        2. Adjacency List: Array of lists where list[i] contains neighbors of vertex i
           - Space: O(V + E)
           - Edge lookup: O(degree)
           - Good for sparse graphs
        
        Most real-world graphs are sparse, so adjacency lists are more common.
        """),
        
        ("Breadth-First Search (BFS)", """
        BFS explores a graph level by level, visiting all neighbors before moving to 
        the next level. It uses a queue to track vertices to visit.
        
        Time Complexity: O(V + E)
        Space Complexity: O(V)
        
        Applications:
        - Finding shortest path in unweighted graphs
        - Level-order traversal
        - Testing if graph is bipartite
        - Finding all connected components
        
        BFS guarantees the shortest path in unweighted graphs because it explores 
        vertices in order of their distance from the source.
        """),
        
        ("Depth-First Search (DFS)", """
        DFS explores a graph by going as deep as possible along each branch before 
        backtracking. It uses a stack (or recursion) to track vertices.
        
        Time Complexity: O(V + E)
        Space Complexity: O(V)
        
        Applications:
        - Detecting cycles
        - Topological sorting
        - Finding strongly connected components
        - Solving mazes and puzzles
        
        DFS is often simpler to implement recursively and is useful when you need to 
        explore all possibilities or detect cycles.
        """),
        
        ("Dijkstra's Algorithm", """
        Dijkstra's algorithm finds the shortest path from a source vertex to all other 
        vertices in a weighted graph with non-negative edge weights. It uses a priority 
        queue to always process the closest unvisited vertex.
        
        Time Complexity: O((V + E) log V) with binary heap
        Space Complexity: O(V)
        
        The algorithm maintains a distance array and repeatedly selects the vertex with 
        minimum distance, updating distances to its neighbors. It's widely used in GPS 
        navigation and network routing protocols.
        """),
    ]
    
    for heading, text in content:
        story.append(Paragraph(heading, styles['Heading2']))
        story.append(Spacer(1, 0.1*inch))
        story.append(Paragraph(text.strip(), styles['BodyText']))
        story.append(Spacer(1, 0.2*inch))
    
    doc.build(story)
    print(f"Created: {output_path}")


if __name__ == "__main__":
    print("Creating sample PDF files for MoodleMind MVP demo...")
    print()
    
    create_pdf_1_data_structures()
    create_pdf_2_algorithms()
    create_pdf_3_sorting()
    create_pdf_4_trees()
    create_pdf_5_graphs()
    
    print()
    print("All PDF files created successfully!")
