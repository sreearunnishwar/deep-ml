def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    m = len(matrix)
    n = len(matrix[0])
    if mode == 'row':
        means = [sum(row)/ n for row in matrix ]
    else:
        means = [sum(row)/m for row in zip(*matrix)]
        


    return means