def pull_data(data_file: str) -> str:
    with open(data_file) as x:
        return x.read().strip()

def traverse(program: str, pattern: str = "roygbv") -> int:
    distance_travelled = 0
    curr_idx = 0
    waypoint_idx = 0 # Always start at r
    prev_waypoint = 0
    while curr_idx < len(program):
        target_waypoint = program[curr_idx]
        waypoint_idx = pattern.find(target_waypoint)
        if waypoint_idx <= prev_waypoint:
            distance_travelled += ((len(pattern) - prev_waypoint) + waypoint_idx)
        else:
            distance_travelled += (waypoint_idx - prev_waypoint)
        prev_waypoint = waypoint_idx
        # print(f"Target waypoint: {target_waypoint}, Waypoint index: {waypoint_idx}, distance travelled: {distance_travelled}")
        curr_idx += 1

    return distance_travelled


def maximize_distance(program: str, pattern: str = "roygbv") -> str:

    optimized_program = ""

    freq = {}
    for letter in program:
        if letter in freq:
            freq[letter] += 1
        else:
            freq[letter] = 1

    if pattern[0] in freq:
        optimized_program += pattern[0] * freq[pattern[0]]
    for letter in pattern[::-1]:
        if letter in freq and letter != pattern[0]:
            optimized_program += letter * freq[letter]

    return optimized_program


if __name__ == "__main__":
    z = pull_data("input.txt")
    # a = traverse(z) # 3529
    # a = traverse("obbvb") # 16, works
    # a = traverse("roygbv") # 11, works
    # a = traverse("vbgyor") # 30, works
    # a = traverse("vvvvvv") # 35, works
    # print(a)
    # o = maximize_distance("rybryb") # 32
    # o = maximize_distance("vrvbvg") # 33
    # o = maximize_distance("groovyyoyo") # 55
    # o = maximize_distance("roygbvroygbvroygbv") # 103
    o = maximize_distance(z)

    optimized_dist = traverse(o)
    print(optimized_dist)
