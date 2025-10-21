import numpy as np

def load_binary_file(file_path):
    with open(file_path, 'rb') as f:
        raw = f.read()
        if len(raw) % 2 != 0:
            raw = raw[:-1]  # Trim trailing byte if needed
        return np.frombuffer(raw, dtype='<u2')  # Little-endian 16-bit unsigned integers

def generate_matrix_sizes(max_rows=32, max_cols=32):
    return [(r, c) for r in range(1, max_rows + 1) for c in range(1, max_cols + 1)]

def find_matrices(data, sizes, std_threshold=0):
    results = []
    total_elements = len(data)
    visited = set()

    for rows, cols in sizes:
        matrix_len = rows * cols
        for i in range(0, total_elements - matrix_len + 1):
            if any((i + k) in visited for k in range(matrix_len)):
                continue

            block = data[i:i + matrix_len]
            reshaped = block.reshape((rows, cols))

            if np.std(reshaped) > std_threshold:
                results.append({
                    'position': i * 2,  # byte offset
                    'size': f'{rows}x{cols}'
                })
                visited.update(range(i, i + matrix_len))

    return results

def scan_for_matrices(file_path, max_rows=32, max_cols=32):
    data = load_binary_file(file_path)
    sizes = generate_matrix_sizes(max_rows, max_cols)
    return find_matrices(data, sizes)

if __name__ == "__main__":
    binary_path = "C:\\Users\\Vance\\Downloads\\    backup.bin"  # Still fine to call it .hex
    matches = scan_for_matrices(binary_path, max_rows=32, max_cols=32)

    print("\nDetected Matrices:")
    for match in matches:
        print(match)
