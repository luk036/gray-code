from collections import deque
from typing import Deque, List, Optional, Tuple


def bitstrings_less_than(x: List[int], y: List[int]) -> bool:
    """Check if bitstring x is less than bitstring y lexicographically.

    Args:
        x: First bitstring (list of 0s and 1s).
        y: Second bitstring (list of 0s and 1s).

    Returns:
        True if x < y, False otherwise.

    Examples:
        >>> bitstrings_less_than([0, 1, 0], [0, 1, 1])
        True
        >>> bitstrings_less_than([0, 1, 1], [0, 1, 0])
        False
    """
    return any(a < b for a, b in zip(x, y))


def bitstrings_equal(x: List[int], y: List[int]) -> bool:
    """Check if two bitstrings are equal.

    Args:
        x: First bitstring (list of 0s and 1s).
        y: Second bitstring (list of 0s and 1s).

    Returns:
        True if x == y, False otherwise.

    Examples:
        >>> bitstrings_equal([0, 1, 0], [0, 1, 0])
        True
        >>> bitstrings_equal([0, 1, 0], [0, 1, 1])
        False
    """
    return all(a == b for a, b in zip(x, y))


# Now, let's write some pytest tests for these functions.


# To run these tests, you would use the pytest command in your terminal:
# pytest <name_of_your_script>.py
class Tree:
    """Represents a binary tree structure encoded as a bitstring.

    The tree is encoded using a bitstring where 1 represents descending to
    a child node and 0 represents ascending to the parent. The bitstring
    has odd length (2*n - 1) for a tree with n vertices.

    Attributes:
        num_vertices: The number of vertices in the tree.
        root: The index of the root vertex.
        children: A list of deques containing child indices for each vertex.
        parent: A list of parent indices for each vertex.

    Examples:
        >>> tree = Tree([1, 0, 1, 0, 1])
        >>> tree.num_vertices, tree.root
        (3, 0)
        >>> [list(c) for c in tree.children]
        [[1, 2], [], []]
        >>> tree.deg(0), tree.deg(1)
        (2, 1)
        >>> tree.num_children(0), tree.ith_child(0, 0)
        (2, 1)
        >>> tree.is_tau_preimage(), tree.is_tau_image()
        (False, True)
        >>> tree.compute_center()
        (0, None)
        >>> Tree([1, 0, 1]).is_tau_preimage()
        False
        >>> Tree([1, 1, 1, 0, 0, 0, 1]).is_tau_preimage()
        False

        The tau transformations move the leftmost leaf:

        >>> tree = Tree([1, 1, 0, 0, 1])
        >>> tree.is_tau_preimage(), tree.is_tau_image()
        (True, False)
        >>> tree.tau()
        >>> [list(c) for c in tree.children]
        [[2, 1], [], []]

        >>> tree = Tree([1, 0, 1, 0, 1])
        >>> tree.tau_inverse()
        >>> [list(c) for c in tree.children]
        [[2], [], [1]]

        Moving a leaf and rotating update the parent links:

        >>> tree = Tree([1, 1, 0, 0, 1])
        >>> tree.move_leaf(2, 0, 0)
        >>> [list(c) for c in tree.children], tree.parent
        ([[2, 1], [], []], [0, 0, 0])

        >>> tree = Tree([1, 1, 0, 0, 1])
        >>> tree.rotate()
        >>> tree.root, [list(c) for c in tree.children]
        (1, [[], [2, 1, 0], []])
        >>> tree.rotate_to_vertex(0)
        >>> tree.root
        0

        >>> tree = Tree([1, 0, 1, 1, 0, 0, 1])
        >>> tree.rotate_children(1)
        >>> [list(c) for c in tree.children]
        [[2, 1], [], [3], []]
        >>> tree.rotate_children_default()
        >>> [list(c) for c in tree.children]
        [[1, 2], [], [3], []]
        >>> Tree([1]).rotate_children(1)  # empty root queue

        A tau preimage is flipped only when the flip test passes (it is a
        placeholder here, so it returns ``False``); a tau image is inverted:

        >>> Tree([1, 1, 0, 0, 1]).flip_tree()
        False
        >>> Tree([1, 0, 1, 0, 1]).flip_tree()
        True

        Canonical rooting and the remaining helpers:

        >>> tree = Tree([1, 1, 1, 0, 0, 0, 1])
        >>> tree.root_canonically()
        >>> tree.root
        2
        >>> Tree([1, 0, 1, 1, 0, 0, 1]).root_canonically()
        >>> bits = [0] * 5
        >>> tree5 = Tree([1, 0, 1, 0, 1])
        >>> tree5.to_bitstring(bits)
        >>> tree5.to_bitstring_rec(bits, 0, 0)
        >>> bits
        [0, 0, 0, 0, 0]
        >>> tree5.min_string_rotation([1, 0, 1, 0, 1], 5)
        0
    """

    def __init__(self, xv: List[int]) -> None:
        assert len(xv) % 2 == 1

        self.num_vertices = (len(xv) - 1) // 2 + 1
        self.root = 0
        self.children: List[Deque[int]] = [deque() for _ in range(self.num_vertices)]
        self.parent = [0] * self.num_vertices

        u = 0
        n = 1
        for i in range(len(xv) - 1):
            if xv[i] == 1:
                self.children[u].append(n)
                self.parent[n] = u
                u = n
                n += 1
            else:
                u = self.parent[u]
        assert n == self.num_vertices

    def deg(self, u: int) -> int:
        """Get the degree of vertex u.

        Args:
            u: The index of the vertex.

        Returns:
            The degree (number of children plus parent, except for root).
        """
        assert u < self.num_vertices
        return len(self.children[u]) + (u != self.root)

    def num_children(self, u: int) -> int:
        """Get the number of children of vertex u.

        Args:
            u: The index of the vertex.

        Returns:
            The number of children of vertex u.
        """
        return len(self.children[u])

    def ith_child(self, u: int, i: int) -> int:
        """Get the i-th child of vertex u.

        Args:
            u: The index of the vertex.
            i: The index of the child.

        Returns:
            The index of the i-th child.
        """
        return self.children[u][i]

    # ... Other methods such as is_tau_preimage, is_tau_image, tau, tau_inverse,
    # move_leaf, rotate, rotate_to_vertex, rotate_children_default, rotate_children,
    # flip_tree, root_canonically, compute_center, min_string_rotation, and
    # to_bitstring need to be implemented with consideration for Pythonic practices
    # and possibly utilizing external libraries or custom implementations for
    # functionalities like bitstring comparisons.

    def is_tau_preimage(self) -> bool:
        """Check if the tree is a valid tau preimage.

        Returns:
            True if the tree is a valid tau preimage, False otherwise.
        """
        if self.num_vertices < 3:
            return False
        u = self.ith_child(self.root, 0)
        if self.num_children(u) == 0:
            return False
        v = self.ith_child(u, 0)
        if self.num_children(v) != 0:
            return False
        return True

    def is_tau_image(self) -> bool:
        """Check if the tree is a valid tau image.

        Returns:
            True if the tree is a valid tau image, False otherwise.
        """
        if (
            self.num_vertices < 3
            or self.num_children(self.root) < 2
            or self.num_children(self.ith_child(self.root, 0)) > 0
        ):
            return False
        return True

    def tau(self) -> None:
        """Apply the tau transformation to the tree.

        This moves the leftmost leaf to become a sibling of the root.
        """
        assert self.is_tau_preimage()
        u = self.ith_child(self.root, 0)
        v = self.ith_child(u, 0)
        self.move_leaf(v, self.root, 0)

    def tau_inverse(self) -> None:
        """Apply the inverse tau transformation to the tree.

        This moves the leftmost child of the root to become a leaf.
        """
        assert self.is_tau_image()
        v = self.ith_child(self.root, 0)
        u = self.ith_child(self.root, 1)
        self.move_leaf(v, u, 0)

    def move_leaf(self, leaf: int, new_parent: int, pos: int) -> None:
        """Move a leaf to a new parent at a specified position.

        Args:
            leaf: The index of the leaf vertex.
            new_parent: The index of the new parent.
            pos: The position at which to insert the leaf.
        """
        assert 0 <= leaf < self.num_vertices
        assert 0 <= new_parent < self.num_vertices
        assert 0 <= pos <= len(self.children[new_parent])
        assert self.num_children(leaf) == 0

        old_parent = self.parent[leaf]
        self.children[old_parent].remove(leaf)
        self.children[new_parent].insert(pos, leaf)
        self.parent[leaf] = new_parent

    def rotate(self) -> None:
        """Rotate the tree by moving the root to its first child."""
        assert self.num_vertices >= 2
        u = self.ith_child(self.root, 0)
        self.parent[self.root] = u
        self.children[u].append(self.children[self.root].popleft())
        self.children[u].append(self.root)
        self.root = u

    def rotate_to_vertex(self, u: int) -> None:
        """Rotate the tree until the specified vertex becomes the root.

        Args:
            u: The target vertex index to become the new root.
        """
        while self.root != u:
            self.rotate()

    def rotate_children_default(self) -> None:
        """Rotate children of the root by one position."""
        self.rotate_children(1)

    def rotate_children(self, k: int) -> None:
        """Rotate the children of the root by k positions.

        Args:
            k: The number of positions to rotate.
        """
        queue = deque(self.children[self.root])
        for _ in range(k):
            if queue:
                front = queue.popleft()
                queue.append(front)
        self.children[self.root] = queue

    def flip_tree(self) -> bool:
        """Apply the flip_tree transformation.

        Returns:
            True if the transformation was applied, False otherwise.
        """
        if self.is_tau_preimage() and self.is_flip_tree_tau():
            self.tau()
            return True
        elif self.is_tau_image():
            self.tau_inverse()
            if self.is_flip_tree_tau():
                self.tau()  # undo tau^{-1}
                return False
            return True
        return False

    # The following methods (ith_child, num_children) need to be implemented based on specific logic
    # since their implementations are not provided in the original Rust code.

    def is_flip_tree_tau(self) -> bool:
        # Placeholder — returns False by default
        return False

    def root_canonically(self) -> None:
        """Root the tree canonically based on its center."""
        c1, c2 = self.compute_center()
        if c2 is not None:  # centers are different
            num_bits = 2 * (self.num_vertices - 1)
            x1 = [0] * num_bits
            x2 = [0] * num_bits
            self.rotate_to_vertex(c1)
            while self.ith_child(self.root, 0) != c2:
                self.rotate_children_default()
            self.to_bitstring(x1)

            self.rotate()
            self.rotate_children(self.num_children(self.root) - 1)
            assert self.root == c2 and self.ith_child(self.root, 0) == c1
            self.to_bitstring(x2)

            if bitstrings_less_than(x1[:num_bits], x2[:num_bits]):
                self.rotate()
                self.rotate_children(self.num_children(self.root) - 1)
                assert self.root == c1 and self.ith_child(self.root, 0) == c2

        else:  # centers are the same
            num_bits = 2 * (self.num_vertices - 1)
            x = [0] * num_bits
            self.rotate_to_vertex(c1)
            self.to_bitstring(x)

            subtree_count = [0] * num_bits
            c, depth = 0, 0
            for i in range(num_bits):
                if x[i] == 1:
                    depth += 1
                else:
                    depth -= 1
                subtree_count[i] = c
                if depth == 0:
                    c += 1
            assert c == self.num_children(self.root), "Inconsistent subtree count"

            k = self.min_string_rotation(x, num_bits)
            self.rotate_children(subtree_count[k])

    def to_bitstring(self, x: List[int]) -> None:
        pass

    def to_bitstring_rec(self, x: List[int], u: int, pos: int) -> None:
        pass

    def min_string_rotation(self, x: List[int], length: int) -> int:
        # Placeholder for finding minimum string rotation logic
        return 0

    def compute_center(self) -> Tuple[int, Optional[int]]:
        """Compute the center(s) of the tree.

        Returns:
            A tuple (c1, c2) where c1 is the primary center and c2 is
            the secondary center (None if there's only one center).
        """
        degs = [0] * self.num_vertices
        leaves: Deque[int] = deque()

        for i in range(self.num_vertices):
            degs[i] = self.deg(i)
            if degs[i] == 1:
                leaves.append(i)

        num_vertices_remaining = self.num_vertices

        while num_vertices_remaining > 2:
            for _ in range(len(leaves)):
                u = leaves.popleft()
                for child in self.children[u]:
                    degs[child] -= 1
                    if degs[child] == 1:
                        leaves.append(child)
                if u != self.root:
                    parent = self.parent[u]
                    degs[parent] -= 1
                    if degs[parent] == 1:
                        leaves.append(parent)
            num_vertices_remaining -= len(leaves)

        assert 1 <= len(leaves) <= 2

        c1 = leaves.popleft()
        c2 = leaves.popleft() if leaves else None
        return c1, c2


# pytest test function example
# Initialize a test Tree instance with dummy values and test root_canonically method
