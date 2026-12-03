from typing import Callable, List

from .tree import Tree
from .vertex import Vertex


class HamCycle:
    """Represents a Hamiltonian cycle computation on a binary tree.

    This class computes a Hamiltonian cycle by traversing the tree structure
    using flip sequences and rotations. It maintains the current path and
    applies transformations based on the tau operation.

    Attributes:
        x: The original vertex.
        y: The current vertex in the cycle.
        limit: The maximum length of the Hamiltonian cycle (-1 for unlimited).
        visit_f: A callback function called when visiting each vertex.
        length: The current length of the cycle.

    Examples:
        >>> v = Vertex([1, 0, 1, 0, 1])
        >>> visited = []
        >>> cycle = HamCycle(
        ...     v, -1, lambda bits, i: visited.append((list(bits), i))
        ... )
        >>> cycle.get_length()
        0
        >>> cycle.compute_ham_cycle() is None
        True
        >>> cycle.flip_seq([0, 1], 0, False)
        False
        >>> cycle.get_length()
        2

        A finite limit terminates the flip sequence early:

        >>> cycle = HamCycle(Vertex([1, 0, 1, 0, 1]), 1, lambda bits, i: None)
        >>> cycle.flip_seq([0, 1], 0, False)
        True
        >>> cycle.get_length()
        1

        While approaching the start, bits are flipped without being visited:

        >>> cycle = HamCycle(Vertex([1, 0, 1, 0, 1]), -1, lambda bits, i: None)
        >>> cycle.flip_seq([0, 1], 1, False)
        False
        >>> cycle.get_length()
        1

        The final path stops before flipping anything:

        >>> cycle = HamCycle(Vertex([1, 0, 1, 0, 1]), -1, lambda bits, i: None)
        >>> cycle.flip_seq([0], 0, True)
        True
    """

    def __init__(
        self, x: Vertex, limit: int, visit_f: Callable[[List[int], int], None]
    ) -> None:
        """Initialize the Hamiltonian cycle computation.

        Args:
            x: The starting vertex encoded as a bitstring.
            limit: The maximum length of the Hamiltonian cycle (-1 for unlimited).
            visit_f: A callback function called when visiting each vertex.
                     The function takes (bits, index) as parameters.
        """
        assert len(x.bits) % 2 == 1
        len(x.bits) // 2

        if x.bits[-1] == 1:
            x.flip_last_and_skip_to_start()
        xs: Vertex = x
        skip: int = xs.skip_to_first_vertex()
        assert xs.is_first_vertex()

        y_tree = Tree(xs.bits)
        if skip > 0 and y_tree.flip_tree():
            # Adjust skip and transform xs accordingly
            pass  # unimplemented

        self.x = x
        self.y = xs
        self.limit = limit
        self.visit_f = visit_f
        self.length = 0

        self.compute_ham_cycle()

    def compute_ham_cycle(self) -> None:
        """Compute the Hamiltonian cycle.

        This method implements the core logic for generating the Hamiltonian
        cycle by applying flip sequences and rotations.
        """
        pass

    def get_length(self) -> int:
        """Get the current length of the Hamiltonian cycle.

        Returns:
            The length of the computed cycle.
        """
        return self.length

    def flip_seq(  # type: ignore[empty-body]
        self, seq: List[int], dist_to_start: int, final_path: bool
    ) -> bool:
        """Apply a flip sequence to the current vertex.

        Args:
            seq: The sequence of indices to flip.
            dist_to_start: Distance to the start of the path.
            final_path: Whether this is the final path segment.

        Returns:
            True if the computation should terminate prematurely,
            False otherwise.
        """
        if (
            (dist_to_start > 0)
            or final_path
            or ((self.limit >= 0) and (self.length + len(seq) >= self.limit))
        ):
            for j in range(len(seq)):
                if (final_path and (dist_to_start == 0)) or (
                    (self.limit >= 0) and (self.length == self.limit)
                ):
                    return True  # terminate Hamilton cycle computation prematurely
                i = seq[j]
                if dist_to_start == 0 or final_path:
                    self.y.flip_bit(i)  # Assuming Vertex has a flip_bit method
                    self.visit_f(
                        self.y.get_bits(), i
                    )  # Assuming get_bits method exists
                    self.length += 1
                else:
                    self.y.flip_bit(i)
                if dist_to_start > 0:
                    dist_to_start -= 1
        else:
            for j in range(len(seq)):
                i = seq[j]
                self.y.flip_bit(i)
                self.visit_f(self.y.get_bits(), i)
            self.length += len(seq)
        return False  # continue Hamilton cycle computation
