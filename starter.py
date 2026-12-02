"""Project 3: Directory Tree: Search and Folder Sizes -- your code.

Fill in every TODO (replace `raise NotImplementedError()`). Keep the function names and
arguments so that run_checks.py can test them. Then run:
    python run_checks.py           # tests (handout example + random tests)
    python run_example.py          # full report for data/example.txt (or another input file)
    python run_experiment.py       # doubling experiment, CSV and plot in results/
"""

from p3_env import *


# ============================================================================
# Task 1 — Build and print the tree
# ============================================================================

def build_tree(files):
    """Build the tree from (path, size) pairs and return the root folder."""
    root = Node(files[0][0].split("/")[0])
    # TODO: for every (path, size): split the path at "/"
    for path, size in files:
        parts = path.split("/")

        # TODO: walk down from the root, creating a folder Node for every missing folder (set parent and add it to children)
        folder = root
        for name in parts[1:-1]:
            if name not in folder.children:
                folder.children[name] = Node(name, parent=folder)
            folder = folder.children[name]

        # TODO: create the file Node (is_file=True, size=size) in the last folder
        file_name = parts[-1]
        folder.children[file_name] = Node(
            file_name,
            parent=folder,
            is_file=True,
            size=size,
        )

    return root


def print_tree(node, depth=0):
    """Print the tree below node (2 spaces per level, children sorted by name)."""
    indent = "  " * depth

    # TODO: print the node: '  ' * depth + name + '/' for a folder, or name + ' (size KB)' for a file
    if node.is_file:
        print(indent + node.name + f" ({node.size} KB)")
    else:
        print(indent + node.name + "/")

        # TODO: for a folder: call print_tree on every child (sorted by name) with depth + 1
        for child in sorted(node.children.values(), key=lambda child: child.name):
            print_tree(child, depth + 1)


# ============================================================================
# Task 2 — Find a file by name: DFS and a hash index
# ============================================================================

def find_dfs(root, name):
    """Find all full paths using DFS."""
    results = []
    stack = [root]

    # traverse tree w/ DFS
    while stack:
        node = stack.pop()
        # check if the file name matches
        if node.is_file:
            if node.name == name:
                results.append(full_path(node))
        else:
            # add folder's children to stack
            for child in node.children.values():
                stack.append(child)
    return sorted(results)

def build_index(root):
    """Hash table mapping file names to full paths."""
    index = {}
    stack = [root]

    # traverse tree w/ DFS
    while stack:
        node = stack.pop()
        if node.is_file:
            # create set if file name isn't in index
            if node.name not in index:
                index[node.name] = set()
            # store the full path of file
            index[node.name].add(full_path(node))
        else:
            # add folder's children to stack
            for child in node.children.values():
                stack.append(child)
    return index

def find_indexed(index, name):
    """Find all full paths using the hash index."""
    # look up file name or return empty list
    paths = index.get(name, [])
    # return matching paths in sorted order
    return sorted(paths)

# ============================================================================
# Task 3 — Folder sizes as a subtree property, and updates
# ============================================================================

def compute_sizes(node):
    """Set every folder's size to the total size inside it; return node's size. O(n)."""
    # TODO: a file just returns its size
    if node.is_file:
        return node.size

    # TODO: a folder: size = sum of compute_sizes(child) over its children; store it in node.size and return it
    total = 0
    for child in node.children.values():
        total += compute_sizes(child)
    node.size = total
    return total


def add_file(root, index, path, size):
    """Add a new file; update only its ancestors and the index."""
    # TODO: walk down the path from the root, creating missing folders (size 0)
    parts = path.split("/")
    folder = root
    for name in parts[1:-1]:
        if name not in folder.children:
            folder.children[name] = Node(name, parent=folder)
        folder = folder.children[name]

    # TODO: create the file node and add path to the set index[name]
    file_name = parts[-1]
    file_node = Node(file_name, parent=folder, is_file=True, size=size)
    folder.children[file_name] = file_node

    if file_name not in index:
        index[file_name] = set()
    index[file_name].add(full_path(file_node))

    # TODO: walk up the parent pointers from the file's folder to the root, adding size to every folder
    node = folder
    while node is not None:
        node.size += size
        node = node.parent


def delete_file(root, index, path):
    """Delete a file; update only its ancestors and the index."""
    # TODO: find the file with get_node
    node = get_node(root, path)
    if node is None or not node.is_file:
        return

    # TODO: remove it from its folder's children and its path from the index (delete the entry when the set becomes empty)
    folder = node.parent
    file_name = node.name
    file_size = node.size

    folder.children.pop(file_name)

    if file_name in index:
        index[file_name].discard(path)
        if not index[file_name]:
            del index[file_name]

    # TODO: walk up from its folder to the root, subtracting its size
    node = folder
    while node is not None:
        node.size -= file_size
        node = node.parent


# ============================================================================
# Task 4 — The k largest files with your own min-heap
# ============================================================================

class MinHeap:
    """Binary min-heap stored in a list (Q[0] is the smallest item)."""

    def __init__(self):
        self.Q = []

    def __len__(self):
        return len(self.Q)

    def peek(self):
        """The smallest item (do not remove it)."""
        return self.Q[0]

    def push(self, item):
        # TODO: append the item at the end of Q
        # TODO: heapify up: while it is smaller than its parent (i - 1) // 2, swap them
        raise NotImplementedError()

    def pop(self):
        """Remove and return the smallest item."""
        # TODO: swap the root with the last item and remove the last item
        # TODO: heapify down from the root: swap with the smaller child (2i + 1 or 2i + 2) while that child is smaller
        # TODO: return the removed smallest item
        raise NotImplementedError()


def largest_files(folder, k):
    """The k largest files under folder as (size, full path), largest first. O(m log k)."""
    heap = MinHeap()
    # TODO: DFS over all files under folder (keep track of the full path)
    # TODO: if len(heap) < k: push (size, path); elif (size, path) > heap.peek(): pop, then push
    # TODO: pop everything (smallest first) and return the list reversed
    raise NotImplementedError()


# ============================================================================
# Full report (provided)
# ============================================================================

def analyze(source, find=("File4.txt",), k=2):
    """Full report for a file list (or text): the tree, searches, folder sizes, an update, and the k largest files. Provided."""
    files = read_files(source)
    root = build_tree(files)
    if len(files) <= 30:
        print_tree(root)
    else:
        print(f"{len(files)} files (tree not printed)")
    index = build_index(root)
    for name in find:
        print(f"\nFind {name}:")
        print("  DFS:  ", find_dfs(root, name))
        print("  index:", find_indexed(index, name))
    compute_sizes(root)
    folders = [x for x in sorted(walk_tree(root), key=full_path) if not x.is_file]
    print("\nFolder sizes (KB):", ", ".join(f"{full_path(x)} {x.size}" for x in folders[:12]),
          "..." if len(folders) > 12 else "")
    print(f"\nThe {k} largest files under {root.name}:", largest_files(root, k))
    return root, index
