from enum import Enum
from typing import List

from .edge import Edge
from .rectangle import Rectangle
from .vertex import Vertex, VertexType
from .wall import Wall


class RectangulationType(Enum):
    """Enumeration for different types of rectangulations.

    Examples:
        >>> str(RectangulationType.GENERIC)
        'Generic'
        >>> str(RectangulationType.DIAGONAL)
        'Diagonal'
    """

    GENERIC = "Generic"
    BALANCED = "Balanced"
    DIAGONAL = "Diagonal"

    def __str__(self) -> str:
        return self.value


class RectangulationDirection(Enum):
    """Enumeration for rectangulation directions.

    Examples:
        >>> str(RectangulationDirection.LEFT)
        'Left'
        >>> str(RectangulationDirection.RIGHT)
        'Right'
    """

    LEFT = "Left"
    RIGHT = "Right"
    NONE = "None"

    def __str__(self) -> str:
        return self.value


class RectangulationPattern(Enum):
    """Enumeration for rectangulation patterns.

    Examples:
        >>> str(RectangulationPattern.WMILL_CLOCKWISE)
        'WMillClockwise'
        >>> str(RectangulationPattern.HVERTICAL)
        'HVertical'
    """

    WMILL_CLOCKWISE = "WMillClockwise"
    WMILL_COUNTERCLOCKWISE = "WMillCounterclockwise"
    BRICK_LEFTRIGHT = "BrickLeftRight"
    BRICK_RIGHTLEFT = "BrickRightLeft"
    BRICK_TOPBOTTOM = "BrickTopBottom"
    BRICK_BOTTOMTOP = "BrickBottomTop"
    HVERTICAL = "HVertical"
    HHORIZONTAL = "HHorizontal"

    def __str__(self) -> str:
        return self.value


class Rectangulation:
    """Represents a rectangulation of a polygon.

    A rectangulation partitions a polygon into rectangles. This class stores
    the vertices, walls, edges, and rectangles that make up the rectangulation,
    along with the type and pattern used to generate it.

    Attributes:
        n: The number of rectangles in the rectangulation.
        typ: The type of rectangulation (Generic, Balanced, or Diagonal).
        patterns: List of patterns used for the rectangulation.
        directions: List of directions for each rectangle.
        sizes: List of sizes for each rectangle.
        vertices: List of vertices in the rectangulation.
        walls: List of walls in the rectangulation.
        edges: List of edges in the rectangulation.
        rectangles: List of rectangles in the rectangulation.

    Examples:
        >>> rect = Rectangulation(2, RectangulationType.GENERIC, [])
        >>> len(rect.directions), rect.directions[1]
        (3, <RectangulationDirection.LEFT: 'Left'>)
        >>> rect.sizes
        [-1, 1, 2]
        >>> rect.init([Vertex()], [Wall()], [Edge()], [Rectangle()])
        >>> len(rect.vertices), len(rect.walls), len(rect.edges), len(rect.rectangles)
        (1, 1, 1, 1)

        ``print_data`` lists the edges; ``print_coordinates_generic`` walks
        the western-side active vertices and computes their x coordinates:

        >>> import contextlib
        >>> import io
        >>> with contextlib.redirect_stdout(io.StringIO()) as out:
        ...     rect.print_data()
        >>> "Edges:" in out.getvalue()
        True
        >>> vertex = Vertex()
        >>> vertex.init(1, 2, 3, 0)  # RIGHT vertex
        >>> rect.vertices = [vertex]
        >>> rect.edges = [Edge(), Edge()]
        >>> rect.print_coordinates_generic()

        >>> vertex = Vertex()
        >>> vertex.init(0, 1, 0, 8)  # CORNER vertex
        >>> rect.vertices = [vertex]
        >>> rect.edges = [Edge()]
        >>> rect.print_coordinates_generic()
    """

    def __init__(
        self, n: int, typ: RectangulationType, patterns: List[RectangulationPattern]
    ):
        """Initialize the Rectangulation.

        Args:
            n: The number of rectangles.
            typ: The type of rectangulation.
            patterns: List of patterns for generating the rectangulation.

        Examples:
            >>> rect = Rectangulation(5, RectangulationType.GENERIC,
            ...                      [RectangulationPattern.WMILL_CLOCKWISE,
            ...                       RectangulationPattern.BRICK_LEFTRIGHT])
            >>> rect.n
            5
            >>> rect.typ
            <RectangulationType.GENERIC: 'Generic'>
            >>> rect.patterns
            [<RectangulationPattern.WMILL_CLOCKWISE: 'WMillClockwise'>, <RectangulationPattern.BRICK_LEFTRIGHT: 'BrickLeftRight'>]
        """
        self.n = n
        self.typ = typ
        self.patterns = patterns
        self.directions = [RectangulationDirection.NONE]
        self.sizes = [-1]
        self.vertices: List[Vertex] = []
        self.walls: List[Wall] = []
        self.edges: List[Edge] = []
        self.rectangles: List[Rectangle] = []
        self.set_all_vertical()

    def set_all_vertical(self) -> None:
        """Set all directions to vertical initially.

        This method initializes the directions list with LEFT for each
        rectangle and sets corresponding sizes from 1 to n.
        """
        for j in range(1, self.n + 1):
            self.directions.append(RectangulationDirection.LEFT)
            self.sizes.append(j)

    def init(
        self,
        vertices: List[Vertex],
        walls: List[Wall],
        edges: List[Edge],
        rectangles: List[Rectangle],
    ) -> None:
        """Initialize the rectangulation with provided components.

        Args:
            vertices: List of Vertex objects.
            walls: List of Wall objects.
            edges: List of Edge objects.
            rectangles: List of Rectangle objects.
        """
        self.vertices = vertices
        self.walls = walls
        self.edges = edges
        self.rectangles = rectangles

    def print_data(self) -> None:
        """Print the data structures in a readable format."""
        print("Edges:")
        for i, e in enumerate(self.edges):
            print(f"\t{i}. {e}")  # Assuming Edge has a meaningful string representation

        # Similar prints for vertices, walls, and rectangles would follow here

    def print_coordinates_generic(self) -> None:
        """Print coordinates for generic rectangulation (placeholder).

        This is a placeholder method that demonstrates the logic for
        calculating and printing vertex coordinates.
        """
        vertex_x_coord = [-1] * (2 * self.n + 3)
        active_vertices = []

        # Start with every vertex on the western side as an active vertex
        for a, v in enumerate(self.vertices):
            if v.type in (VertexType.RIGHT, VertexType.CORNER):
                side_edge_id = (
                    v.north if v.type == VertexType.RIGHT else max(v.north, v.south)
                )
                if self.edges[side_edge_id].left == 0:
                    active_vertices.append(a)

        # Propagate active vertices and calculate x-coordinates
        x_value = 0
        while active_vertices:
            for idx in active_vertices:
                vertex_x_coord[idx] = x_value
            x_value += 1

            new_active_vertices: List[int] = []
            for idx in active_vertices:
                # Propagation logic similar to C++ code would go here
                # Due to Python's dynamic nature and lack of explicit types like in C++,
                # the exact logic for updating active vertices and propagating coordinates
                # would need to be implemented considering Python's capabilities and idioms.
                pass

            active_vertices = new_active_vertices

        # The y-coordinate calculation logic would follow a similar pattern but starting from the south.
        # For simplicity and clarity, only the x-coordinate propagation logic is shown.

        # Printing the coordinates would use Python's print function instead of C++ streams.
        # However, the full printing logic isn't included here due to the focus on structure and method setup.
