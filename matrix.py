class Matrix:
    # auxiliary boolean functions
    @staticmethod
    def isint(a):
        return isinstance(a, int)

    def ismatrix(self):
        return isinstance(self, Matrix)

    def isinlimit(self, row, col):
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return True
        else:
            return False

    def issamesize(self, other):
        if self.rows == other.rows and self.cols == other.cols:
            return True
        else:
            return False

    # initialization and construction
    def __init__(self, rows, cols):
        if self.isint(rows) and self.isint(cols) and rows > 0 and cols > 0:
            self.rows = rows
            self.cols = cols
            self.matrix = [[0] * cols for _ in range(rows)]
        else:
            raise ValueError("Некорректный ввод")

    def set(self, row, col, obj):
        if not (self.isint(row) and self.isint(col)):
            raise ValueError("Некорректный ввод")
            return
        if not (self.isinlimit(row, col)):
            raise ValueError("Выход за пределы матрицы")
            return
        if self.isint(obj):
            self.matrix[row][col] = obj
        else:
            raise ValueError("Некорректный ввод")

    def __str__(self):
        col_widths = [max(len(str(self.matrix[r][c])) for r in range(self.rows)) for c in range(self.cols)]

        lines = []
        for row in self.matrix:
            formatted_row = "  ".join(f"{val:>{col_widths[c]}}" for c, val in enumerate(row))
            lines.append(f"| {formatted_row} |")

        return "\n".join(lines)

    # linear operations
    def __add__(self, other):
        if not(other.ismatrix()):
            raise ValueError("Нельзя складывать матрицы и не матрицы")
            return None
        if not(Matrix.issamesize(self, other)):
            raise RuntimeError("Матрицы разных размеров")
            return None
        result = Matrix(self.rows, self.cols)
        for i in range(result.rows):
            for j in range(result.cols):
                result.matrix[i][j] = self.matrix[i][j] + other.matrix[i][j]
        return result

    def __sub__(self, other):
        if not(other.ismatrix()):
            raise ValueError("Нельзя складывать матрицы и не матрицы")
            return None
        if not(Matrix.issamesize(self, other)):
            raise RuntimeError("Матрицы разных размеров")
            return None
        result = Matrix(self.rows, self.cols)
        for i in range(result.rows):
            for j in range(result.cols):
                result.matrix[i][j] = self.matrix[i][j] - other.matrix[i][j]
        return result

    
            