def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    res = []
    res = [ [x*scalar for x in row]for row in matrix]
    return res