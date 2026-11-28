def get_input(filename: str) -> str:
    print(f"[LOG] Reading input from {filename}...")
    with open(filename, "r", encoding="UTF-8") as f:
        return f.read()


def solve_part_two(data_string):
    vertices = []
    for line in data_string.strip().split("\n"):
        if "," in line:
            vertices.append(list(map(int, line.split(","))))

    print(f"[LOG] Parsed {len(vertices)} red tiles.")

    # 1. Prepare Coordinate Compression for the 'Inside' check
    unique_x = sorted(list(set(v[0] for v in vertices)))
    unique_y = sorted(list(set(v[1] for v in vertices)))
    x_map = {val: i for i, val in enumerate(unique_x)}
    y_map = {val: i for i, val in enumerate(unique_y)}

    # 2. Build the 'Inside' Grid (True if Red/Green, False otherwise)
    # This represents the area of the unit squares
    grid = [[False for _ in range(len(unique_x) - 1)] for _ in range(len(unique_y) - 1)]

    print("[LOG] Filling internal grid...")
    for y_idx in range(len(unique_y) - 1):
        y_mid = (unique_y[y_idx] + unique_y[y_idx + 1]) / 2
        nodes = []
        for i in range(len(vertices)):
            p1, p2 = vertices[i], vertices[(i + 1) % len(vertices)]
            if (p1[1] < y_mid <= p2[1]) or (p2[1] < y_mid <= p1[1]):
                nodes.append(p1[0])
        nodes.sort()
        for i in range(0, len(nodes), 2):
            start_x, end_x = nodes[i], nodes[i + 1]
            for x_idx in range(len(unique_x) - 1):
                x_mid = (unique_x[x_idx] + unique_x[x_idx + 1]) / 2
                if start_x < x_mid < end_x:
                    grid[y_idx][x_idx] = True

    # 3. Compute 2D Prefix Sums (Integral Image)
    # This allows us to check if a rectangle is 100% green in O(1) time
    H, W = len(grid), len(grid[0])
    prefix_sum = [[0] * (W + 1) for _ in range(H + 1)]
    for r in range(H):
        for c in range(W):
            prefix_sum[r + 1][c + 1] = (
                grid[r][c]
                + prefix_sum[r][c + 1]
                + prefix_sum[r + 1][c]
                - prefix_sum[r][c]
            )

    def is_solid(x1, y1, x2, y2):
        # Convert coordinate bounds to grid indices
        ix1, ix2 = sorted([x_map[x1], x_map[x2]])
        iy1, iy2 = sorted([y_map[y1], y_map[y2]])

        # Area in 'grid units' should match the number of True cells
        expected_cells = (ix2 - ix1) * (iy2 - iy1)
        actual_cells = (
            prefix_sum[iy2][ix2]
            - prefix_sum[iy1][ix2]
            - prefix_sum[iy2][ix1]
            + prefix_sum[iy1][ix1]
        )
        return actual_cells == expected_cells

    # 4. Check all pairs of Red Tiles
    max_area = 0
    print("[LOG] Checking pairs of red tiles...")
    for i in range(len(vertices)):
        v1 = vertices[i]
        for j in range(i + 1, len(vertices)):
            v2 = vertices[j]

            # Skip if they are on the same line (area 0)
            if v1[0] == v2[0] or v1[1] == v2[1]:
                # But wait, the prompt says "thin rectangles" are possible!
                # (e.g., 7,3 and 2,3 is area 6).
                # In grid terms, a line of tiles has a thickness of 1.
                pass

            # Calculate Area: (width + 1) * (height + 1) because tiles are 1x1
            area = (abs(v1[0] - v2[0]) + 1) * (abs(v1[1] - v2[1]) + 1)

            if area > max_area:
                if is_solid(v1[0], v1[1], v2[0], v2[1]):
                    max_area = area

    print(f"[LOG] Final Result: {max_area}")
    return max_area


if __name__ == "__main__":
    print(solve_part_two(get_input("input.txt")))
