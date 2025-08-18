"""
Operator Overloading - Custom Behavior for Built-in Operators

This module demonstrates how to implement custom behavior for Python's
built-in operators using magic methods like __add__, __sub__, __eq__, etc.
"""

from typing import Any, List, Union
import math


class Vector:
    """Mathematical vector with operator overloading."""
    
    def __init__(self, x: float, y: float, z: float = 0):
        self.x = float(x)
        self.y = float(y)
        self.z = float(z)
    
    def __str__(self) -> str:
        return f"Vector({self.x}, {self.y}, {self.z})"
    
    def __repr__(self) -> str:
        return f"Vector({self.x}, {self.y}, {self.z})"
    
    # Arithmetic operators
    def __add__(self, other: 'Vector') -> 'Vector':
        """Vector addition: v1 + v2"""
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y, self.z + other.z)
    
    def __sub__(self, other: 'Vector') -> 'Vector':
        """Vector subtraction: v1 - v2"""
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x - other.x, self.y - other.y, self.z - other.z)
    
    def __mul__(self, scalar: Union[int, float]) -> 'Vector':
        """Scalar multiplication: v * scalar
        
        This method handles: vector * scalar
        Example: Vector(1, 2, 3) * 5
        
        When Python sees: v * 5
        1. It calls v.__mul__(5)
        2. If __mul__ returns NotImplemented, Python tries __rmul__
        3. If __rmul__ doesn't exist or returns NotImplemented, TypeError is raised
        """
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vector(self.x * scalar, self.y * scalar, self.z * scalar)
    
    def __rmul__(self, scalar: Union[int, float]) -> 'Vector':
        """Reverse scalar multiplication: scalar * v
        
        This method handles: scalar * vector (when scalar doesn't have __mul__)
        Example: 5 * Vector(1, 2, 3)
        
        When Python sees: 5 * v
        1. It first tries to call 5.__mul__(v) - but int doesn't know about Vector
        2. int.__mul__ returns NotImplemented
        3. Python then calls v.__rmul__(5) as a fallback
        4. This allows scalar * vector to work even though int doesn't know about Vector
        
        The implementation simply calls self * scalar to reuse the __mul__ logic.
        This ensures that 5 * v and v * 5 give the same result.
        """
        return self * scalar
    
    def __truediv__(self, scalar: Union[int, float]) -> 'Vector':
        """Scalar division: v / scalar"""
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        if scalar == 0:
            raise ZeroDivisionError("Cannot divide vector by zero")
        return Vector(self.x / scalar, self.y / scalar, self.z / scalar)
    
    def __floordiv__(self, scalar: Union[int, float]) -> 'Vector':
        """Integer division: v // scalar"""
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        if scalar == 0:
            raise ZeroDivisionError("Cannot divide vector by zero")
        return Vector(self.x // scalar, self.y // scalar, self.z // scalar)
    
    def __mod__(self, scalar: Union[int, float]) -> 'Vector':
        """Modulo operation: v % scalar"""
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        if scalar == 0:
            raise ZeroDivisionError("Cannot use modulo with zero")
        return Vector(self.x % scalar, self.y % scalar, self.z % scalar)
    
    def __pow__(self, power: Union[int, float]) -> 'Vector':
        """Power operation: v ** power"""
        if not isinstance(power, (int, float)):
            return NotImplemented
        return Vector(self.x ** power, self.y ** power, self.z ** power)
    
    # Comparison operators
    def __eq__(self, other: Any) -> bool:
        """Equality: v1 == v2"""
        if not isinstance(other, Vector):
            return False
        return (self.x == other.x and self.y == other.y and self.z == other.z)
    
    def __lt__(self, other: 'Vector') -> bool:
        """Less than: v1 < v2 (compares magnitude)"""
        if not isinstance(other, Vector):
            return NotImplemented
        return self.magnitude() < other.magnitude()
    
    def __le__(self, other: 'Vector') -> bool:
        """Less than or equal: v1 <= v2"""
        if not isinstance(other, Vector):
            return NotImplemented
        return self < other or self == other
    
    def __gt__(self, other: 'Vector') -> bool:
        """Greater than: v1 > v2"""
        if not isinstance(other, Vector):
            return NotImplemented
        return not self <= other
    
    def __ge__(self, other: 'Vector') -> bool:
        """Greater than or equal: v1 >= v2"""
        if not isinstance(other, Vector):
            return NotImplemented
        return not self < other
    
    # Unary operators
    def __neg__(self) -> 'Vector':
        """Negation: -v"""
        return Vector(-self.x, -self.y, -self.z)
    
    def __pos__(self) -> 'Vector':
        """Positive: +v"""
        return Vector(+self.x, +self.y, +self.z)
    
    def __abs__(self) -> float:
        """Absolute value: abs(v)"""
        return self.magnitude()
    
    # Container-like operations
    def __len__(self) -> int:
        """Length: len(v) - returns number of dimensions"""
        return 3
    
    def __getitem__(self, index: int) -> float:
        """Indexing: v[0], v[1], v[2]"""
        if index == 0:
            return self.x
        elif index == 1:
            return self.y
        elif index == 2:
            return self.z
        else:
            raise IndexError("Vector index out of range")
    
    def __setitem__(self, index: int, value: float) -> None:
        """Assignment: v[0] = value"""
        if index == 0:
            self.x = float(value)
        elif index == 1:
            self.y = float(value)
        elif index == 2:
            self.z = float(value)
        else:
            raise IndexError("Vector index out of range")
    
    # Mathematical methods
    def magnitude(self) -> float:
        """Calculate the magnitude (length) of the vector."""
        return math.sqrt(self.x**2 + self.y**2 + self.z**2)
    
    def dot(self, other: 'Vector') -> float:
        """Calculate the dot product with another vector."""
        if not isinstance(other, Vector):
            raise TypeError("Can only compute dot product with another Vector")
        return self.x * other.x + self.y * other.y + self.z * other.z
    
    def cross(self, other: 'Vector') -> 'Vector':
        """Calculate the cross product with another vector."""
        if not isinstance(other, Vector):
            raise TypeError("Can only compute cross product with another Vector")
        return Vector(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x
        )


class Matrix:
    """Simple 2x2 matrix with operator overloading."""
    
    def __init__(self, a: float, b: float, c: float, d: float):
        self.a = float(a)
        self.b = float(b)
        self.c = float(c)
        self.d = float(d)
    
    def __str__(self) -> str:
        return f"Matrix([[{self.a}, {self.b}], [{self.c}, {self.d}]])"
    
    def __repr__(self) -> str:
        return f"Matrix({self.a}, {self.b}, {self.c}, {self.d})"
    
    def __add__(self, other: 'Matrix') -> 'Matrix':
        """Matrix addition."""
        if not isinstance(other, Matrix):
            return NotImplemented
        return Matrix(
            self.a + other.a, self.b + other.b,
            self.c + other.c, self.d + other.d
        )
    
    def __sub__(self, other: 'Matrix') -> 'Matrix':
        """Matrix subtraction."""
        if not isinstance(other, Matrix):
            return NotImplemented
        return Matrix(
            self.a - other.a, self.b - other.b,
            self.c - other.c, self.d - other.d
        )
    
    def __mul__(self, other: Union['Matrix', float, int]) -> 'Matrix':
        """Matrix multiplication or scalar multiplication."""
        if isinstance(other, (int, float)):
            return Matrix(
                self.a * other, self.b * other,
                self.c * other, self.d * other
            )
        elif isinstance(other, Matrix):
            return Matrix(
                self.a * other.a + self.b * other.c,
                self.a * other.b + self.b * other.d,
                self.c * other.a + self.d * other.c,
                self.c * other.b + self.d * other.d
            )
        else:
            return NotImplemented
    
    def __rmul__(self, scalar: Union[int, float]) -> 'Matrix':
        """Reverse scalar multiplication."""
        return self * scalar
    
    def __eq__(self, other: Any) -> bool:
        """Matrix equality."""
        if not isinstance(other, Matrix):
            return False
        return (self.a == other.a and self.b == other.b and
                self.c == other.c and self.d == other.d)
    
    def determinant(self) -> float:
        """Calculate the determinant."""
        return self.a * self.d - self.b * self.c


class SmartList:
    """List-like object with custom operator behavior."""
    
    def __init__(self, items: List[Any] = None):
        self._items = items or []
    
    def __str__(self) -> str:
        return f"SmartList({self._items})"
    
    def __repr__(self) -> str:
        return f"SmartList({self._items})"
    
    # Container operations
    def __len__(self) -> int:
        return len(self._items)
    
    def __getitem__(self, index: Union[int, slice]) -> Any:
        return self._items[index]
    
    def __setitem__(self, index: Union[int, slice], value: Any) -> None:
        self._items[index] = value
    
    def __delitem__(self, index: Union[int, slice]) -> None:
        del self._items[index]
    
    def __contains__(self, item: Any) -> bool:
        return item in self._items
    
    # Concatenation and repetition
    def __add__(self, other: 'SmartList') -> 'SmartList':
        """Concatenation: list1 + list2"""
        if not isinstance(other, SmartList):
            return NotImplemented
        return SmartList(self._items + other._items)
    
    def __mul__(self, n: int) -> 'SmartList':
        """Repetition: list * n"""
        if not isinstance(n, int):
            return NotImplemented
        if n < 0:
            n = 0
        return SmartList(self._items * n)
    
    def __rmul__(self, n: int) -> 'SmartList':
        """Reverse repetition: n * list"""
        return self * n
    
    # Comparison
    def __eq__(self, other: Any) -> bool:
        if not isinstance(other, SmartList):
            return False
        return self._items == other._items
    
    def __lt__(self, other: 'SmartList') -> bool:
        """Lexicographic comparison."""
        if not isinstance(other, SmartList):
            return NotImplemented
        return self._items < other._items
    
    # Iterator support
    def __iter__(self):
        return iter(self._items)
    
    # Methods
    def append(self, item: Any) -> None:
        self._items.append(item)
    
    def extend(self, items: List[Any]) -> None:
        self._items.extend(items)


class Polynomial:
    """Polynomial with operator overloading."""
    
    def __init__(self, coefficients: List[float]):
        # Remove trailing zeros
        while coefficients and coefficients[-1] == 0:
            coefficients.pop()
        self.coefficients = coefficients or [0]
    
    def __str__(self) -> str:
        if len(self.coefficients) == 1 and self.coefficients[0] == 0:
            return "0"
        
        terms = []
        for i, coef in enumerate(self.coefficients):
            if coef == 0:
                continue
            
            if i == 0:
                term = str(coef)
            elif i == 1:
                term = f"{coef}x" if coef != 1 else "x"
            else:
                term = f"{coef}x^{i}" if coef != 1 else f"x^{i}"
            
            terms.append(term)
        
        return " + ".join(terms) if terms else "0"
    
    def __repr__(self) -> str:
        return f"Polynomial({self.coefficients})"
    
    def __add__(self, other: 'Polynomial') -> 'Polynomial':
        """Polynomial addition."""
        if not isinstance(other, Polynomial):
            return NotImplemented
        
        max_len = max(len(self.coefficients), len(other.coefficients))
        result = []
        
        for i in range(max_len):
            a = self.coefficients[i] if i < len(self.coefficients) else 0
            b = other.coefficients[i] if i < len(other.coefficients) else 0
            result.append(a + b)
        
        return Polynomial(result)
    
    def __sub__(self, other: 'Polynomial') -> 'Polynomial':
        """Polynomial subtraction."""
        if not isinstance(other, Polynomial):
            return NotImplemented
        
        max_len = max(len(self.coefficients), len(other.coefficients))
        result = []
        
        for i in range(max_len):
            a = self.coefficients[i] if i < len(self.coefficients) else 0
            b = other.coefficients[i] if i < len(other.coefficients) else 0
            result.append(a - b)
        
        return Polynomial(result)
    
    def __mul__(self, other: Union['Polynomial', float, int]) -> 'Polynomial':
        """Polynomial multiplication or scalar multiplication."""
        if isinstance(other, (int, float)):
            return Polynomial([coef * other for coef in self.coefficients])
        elif isinstance(other, Polynomial):
            result_len = len(self.coefficients) + len(other.coefficients) - 1
            result = [0] * result_len
            
            for i, coef1 in enumerate(self.coefficients):
                for j, coef2 in enumerate(other.coefficients):
                    result[i + j] += coef1 * coef2
            
            return Polynomial(result)
        else:
            return NotImplemented
    
    def __rmul__(self, scalar: Union[int, float]) -> 'Polynomial':
        """Reverse scalar multiplication."""
        return self * scalar
    
    def __eq__(self, other: Any) -> bool:
        """Polynomial equality."""
        if not isinstance(other, Polynomial):
            return False
        return self.coefficients == other.coefficients
    
    def evaluate(self, x: float) -> float:
        """Evaluate the polynomial at x."""
        result = 0
        for i, coef in enumerate(self.coefficients):
            result += coef * (x ** i)
        return result


def demonstrate_vector_operations():
    """Demonstrate vector operations."""
    
    print("=== Vector Operations ===\n")
    
    v1 = Vector(1, 2, 3)
    v2 = Vector(4, 5, 6)
    
    print(f"v1 = {v1}")
    print(f"v2 = {v2}")
    print(f"v1 + v2 = {v1 + v2}")
    print(f"v1 - v2 = {v1 - v2}")
    print(f"v1 * 2 = {v1 * 2}")
    print(f"2 * v1 = {2 * v1}")
    print(f"v1 / 2 = {v1 / 2}")
    print(f"-v1 = {-v1}")
    print(f"|v1| = {abs(v1)}")
    print(f"v1[0] = {v1[0]}")
    print(f"v1[1] = {v1[1]}")
    print(f"v1[2] = {v1[2]}")
    
    # Vector indexing
    v1[0] = 10
    print(f"After v1[0] = 10: {v1}")
    
    # Dot and cross products
    print(f"v1 · v2 = {v1.dot(v2)}")
    print(f"v1 × v2 = {v1.cross(v2)}")
    
    # Comparisons
    print(f"v1 < v2: {v1 < v2}")
    print(f"v1 == v2: {v1 == v2}")


def demonstrate_matrix_operations():
    """Demonstrate matrix operations."""
    
    print("\n=== Matrix Operations ===\n")
    
    m1 = Matrix(1, 2, 3, 4)
    m2 = Matrix(5, 6, 7, 8)
    
    print(f"m1 = {m1}")
    print(f"m2 = {m2}")
    print(f"m1 + m2 = {m1 + m2}")
    print(f"m1 - m2 = {m1 - m2}")
    print(f"m1 * m2 = {m1 * m2}")
    print(f"m1 * 2 = {m1 * 2}")
    print(f"det(m1) = {m1.determinant()}")


def demonstrate_smart_list():
    """Demonstrate smart list operations."""
    
    print("\n=== Smart List Operations ===\n")
    
    list1 = SmartList([1, 2, 3])
    list2 = SmartList([4, 5, 6])
    
    print(f"list1 = {list1}")
    print(f"list2 = {list2}")
    print(f"list1 + list2 = {list1 + list2}")
    print(f"list1 * 3 = {list1 * 3}")
    print(f"3 * list1 = {3 * list1}")
    print(f"len(list1) = {len(list1)}")
    print(f"list1[0] = {list1[0]}")
    print(f"2 in list1: {2 in list1}")
    print(f"5 in list1: {5 in list1}")
    
    # Iteration
    print("Iterating over list1:")
    for item in list1:
        print(f"  {item}")


def demonstrate_polynomial():
    """Demonstrate polynomial operations."""
    
    print("\n=== Polynomial Operations ===\n")
    
    p1 = Polynomial([1, 2, 3])  # 1 + 2x + 3x²
    p2 = Polynomial([1, 1])     # 1 + x
    
    print(f"p1 = {p1}")
    print(f"p2 = {p2}")
    print(f"p1 + p2 = {p1 + p2}")
    print(f"p1 - p2 = {p1 - p2}")
    print(f"p1 * p2 = {p1 * p2}")
    print(f"p1 * 2 = {p1 * 2}")
    print(f"p1(2) = {p1.evaluate(2)}")


def demonstrate_complex_operations():
    """Demonstrate complex operator combinations."""
    
    print("\n=== Complex Operations ===\n")
    
    # Vector operations with matrices
    v = Vector(1, 2, 3)
    m = Matrix(1, 2, 3, 4)
    
    print(f"Vector: {v}")
    print(f"Matrix: {m}")
    print(f"Vector magnitude: {abs(v)}")
    print(f"Matrix determinant: {m.determinant()}")
    
    # Polynomial evaluation
    p = Polynomial([1, 0, 1])  # 1 + x²
    print(f"Polynomial: {p}")
    for x in [0, 1, 2, 3]:
        print(f"p({x}) = {p.evaluate(x)}")
    
    # Smart list with different types
    mixed_list = SmartList([1, "hello", Vector(1, 2), 3.14])
    print(f"Mixed list: {mixed_list}")
    print(f"Length: {len(mixed_list)}")
    print(f"Contains Vector(1, 2): {Vector(1, 2) in mixed_list}")


def demonstrate_error_handling():
    """Demonstrate error handling in operator overloading."""
    
    print("\n=== Error Handling ===\n")
    
    v = Vector(1, 2, 3)
    
    # Type errors
    try:
        result = v + "not a vector"
        print(f"v + 'not a vector' = {result}")
    except TypeError as e:
        print(f"TypeError: {e}")
    
    try:
        result = v * "not a number"
        print(f"v * 'not a number' = {result}")
    except TypeError as e:
        print(f"TypeError: {e}")
    
    # Division by zero
    try:
        result = v / 0
        print(f"v / 0 = {result}")
    except ZeroDivisionError as e:
        print(f"ZeroDivisionError: {e}")
    
    # Index errors
    try:
        value = v[5]
        print(f"v[5] = {value}")
    except IndexError as e:
        print(f"IndexError: {e}")


if __name__ == "__main__":
    demonstrate_vector_operations()
    demonstrate_matrix_operations()
    demonstrate_smart_list()
    demonstrate_polynomial()
    demonstrate_complex_operations()
    demonstrate_error_handling()
    
    print("\n=== All Operator Overloading Demonstrations Complete ===")
