class Matrix:
    # auxiliary boolean functions
    @staticmethod
    def isint(a):
        return isinstance(a, int) and not isinstance(a, bool)

    @staticmethod
    def isnum(a):
        return isinstance(a, (int, float)) and not isinstance(a, bool)

    @staticmethod
    def ismatrix(a):
        return isinstance(a, Matrix)

    def isinlimit(self, row, col):
        return 0 <= row < self.rows and 0 <= col < self.cols

    def issamesize(self, other):
        return self.rows == other.rows and self.cols == other.cols

    def issquare(self):
        return self.rows == self.cols

    # initialization and construction
    def __init__(self, rows, cols=None):
        # rows is a 2D-list, cols is not given
        if cols is None:
            data = rows
            if not isinstance(data, list) or len(data) == 0:
                raise ValueError("Некорректный ввод")
            if not all(isinstance(row, list) and len(row) > 0 for row in data):
                raise ValueError("Некорректный ввод")

            num_cols = len(data[0])
            for row in data:
                if len(row) != num_cols:
                    raise ValueError("Все строки матрицы должны быть одинаковой длины")
                if not all(self.isnum(val) for val in row):
                    raise ValueError("Матрица может содержать только числа")

            self.rows = len(data)
            self.cols = num_cols
            self.matrix = [row[:] for row in data]

        # rows and cols are integer numbers
        else:
            if self.isint(rows) and self.isint(cols) and rows > 0 and cols > 0:
                self.rows = rows
                self.cols = cols
                self.matrix = [[0] * cols for _ in range(rows)]
            else:
                raise ValueError("Некорректный ввод")


    def set(self, row, col, obj):
        if not (self.isint(row) and self.isint(col)):
            raise ValueError("Некорректный ввод")
        if not self.isinlimit(row, col):
            raise ValueError("Выход за пределы матрицы")
        if self.isnum(obj):
            self.matrix[row][col] = obj
        else:
            raise ValueError("Некорректный ввод")

    def __str__(self):
        col_widths = [max(len(str(round(self.matrix[r][c], 4))) for r in range(self.rows)) for c in range(self.cols)]

        lines = []
        for row in self.matrix:
            formatted_row = "  ".join(f"{round(val, 4):>{col_widths[c]}}" for c, val in enumerate(row))
            lines.append(f"| {formatted_row} |")

        return "\n".join(lines)

    __repr__ = __str__

    # addition, substraction, comparision
    def __add__(self, other):
        if not self.ismatrix(other):
            raise TypeError("Нельзя складывать матрицы и не матрицы")
        if not self.issamesize(other):
            raise ValueError("Матрицы разных размеров")
        result = Matrix(self.rows, self.cols)
        for i in range(result.rows):
            for j in range(result.cols):
                result.matrix[i][j] = self.matrix[i][j] + other.matrix[i][j]
        return result

    def __sub__(self, other):
        if not self.ismatrix(other):
            raise TypeError("Нельзя вычитать матрицы и не матрицы")
        if not self.issamesize(other):
            raise ValueError("Матрицы разных размеров")
        result = Matrix(self.rows, self.cols)
        for i in range(result.rows):
            for j in range(result.cols):
                result.matrix[i][j] = self.matrix[i][j] - other.matrix[i][j]
        return result

    def __eq__(self, other):
        if not self.ismatrix(other):
            return False
        if not self.issamesize(other):
            return False
        for i in range(self.rows):
            for j in range(self.cols):
                if self.matrix[i][j] != other.matrix[i][j]:
                    return False
        return True

    # multiplication, division, tranposition
    def __mul__(self, other):
        if self.isnum(other):
            # scalar multiplication
            result = Matrix(self.rows, self.cols)
            for i in range(self.rows):
                for j in range(self.cols):
                    result.matrix[i][j] = self.matrix[i][j] * other
            return result
        if self.ismatrix(other):
            # matrix multiplication
            if self.cols == other.rows:
                result = Matrix(self.rows, other.cols)
                for i in range(self.rows):
                    for j in range(other.cols):
                        total = 0
                        for k in range(self.cols):
                            total += self.matrix[i][k] * other.matrix[k][j]
                        result.matrix[i][j] = total
                return result
            else:
                raise ValueError("Операция умножения не определена для данных матриц")
        raise TypeError("Матрицу можно умножать только на число или другую матрицу")

    def __rmul__(self, other):
        if self.isnum(other):
            return self.__mul__(other)
        raise TypeError("Матрицу можно умножать только на число или другую матрицу")

    def __truediv__(self, other):
        if not self.isnum(other):
            raise TypeError("Матрицу можно делить только на число")
        if other == 0:
            raise ZeroDivisionError("Деление матрицы на ноль невозможно")
        result = Matrix(self.rows, self.cols)
        for i in range(self.rows):
            for j in range(self.cols):
                result.matrix[i][j] = self.matrix[i][j] / other
        return result

    # another simple functions
    def transpose(self):
        result = Matrix(self.cols, self.rows)
        for i in range(self.rows):
            for j in range(self.cols):
                result.matrix[j][i] = self.matrix[i][j]
        return result

    def __neg__(self):
        return self * -1

    def __pow__(self, pow):
        if not self.issquare():
            raise ValueError("Возведение в степень доступно только для квадратных матриц")
        if not (self.isint(pow) and pow > 0):
            raise ValueError("Степень должна быть целым положительным числом")
        result = Matrix(self.rows, self.cols)
        result.matrix = [row[:] for row in self.matrix]
        for i in range(pow - 1):
            result = self * result
        return result

    # determinant
    def det(self):
        if not self.issquare():
            raise ValueError("Определитель считается только для квадратной матрицы")
        triag, sign = self.gauss()
        if sign == 0:
            return 0
        return triag.dettriag(sign)

    def dettriag(self, sign):
        total = 1
        for i in range(self.rows):
            total *= self.matrix[i][i]
        return sign * round(total, 6)

    def gauss(self):
        copy = [row[:] for row in self.matrix]
        n = self.rows
        sign = 1
        for i in range(n):
            if abs(copy[i][i]) < 1e-12:
                j = i + 1
                while j < n and abs(copy[j][i]) < 1e-12:
                    j += 1
                if j == n:
                    return Matrix(n, n), 0
                copy[i], copy[j] = copy[j], copy[i]
                sign *= -1
            for j in range(i + 1, n):
                fac = copy[j][i] / copy[i][i]
                for k in range(n):
                    copy[j][k] -= fac * copy[i][k]
        new_matrix = Matrix(n, n)
        new_matrix.matrix = copy
        return new_matrix, sign

    # invertion
    def invert(self):
        if not self.issquare():
            raise ValueError("Обратная матрица существует только для квадратной матрицы")
        #gauss-jordan method
        copy = [row[:] for row in self.matrix]
        n = self.rows
        ed_mtx = Matrix(n, n)
        for m in range(n):
            ed_mtx.matrix[m][m] = 1
        for i in range(n):
            if abs(copy[i][i]) < 1e-12:
                j = i + 1
                while j < n and abs(copy[j][i]) < 1e-12:
                    j += 1
                if j == n:
                    raise ValueError("Матрица вырожденная, обратной матрицы не существует")
                copy[i], copy[j], ed_mtx.matrix[i], ed_mtx.matrix[j] = copy[j], copy[i], ed_mtx.matrix[j], ed_mtx.matrix[i]
            pivot = copy[i][i]
            for k in range(n):
                copy[i][k] /= pivot
                ed_mtx.matrix[i][k] /= pivot
            for j in range(n):
                if i == j:
                    continue
                fac = copy[j][i]
                for k in range(n):
                    copy[j][k] -= fac * copy[i][k]
                    ed_mtx.matrix[j][k] -= fac * ed_mtx.matrix[i][k]
        return ed_mtx
    