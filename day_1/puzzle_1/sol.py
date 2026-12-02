
def pull_data(data_file: str) -> list[str]:
    with open(data_file) as x:
        return x.read().split("\n")

def count_freq(parsed_data: list[str]) -> dict:
    d = {}
    for num in parsed_data:
        if num in d:
            d[num] += 1
        else:
            d[num] = 1
    return d

def top_three(freq_table: dict) -> list[int]:
    tk = dict(sorted(freq_table.items(), key=lambda item: item[1]))
    return list(tk.keys())[-3:]

def bottom_three(freq_table: dict) -> list[int]:
    tk = dict(sorted(freq_table.items(), key=lambda item: item[1]))
    return list(tk.keys())[:4]

if __name__ == "__main__":
    x = pull_data("input.txt")
    d = count_freq(x)
    t = top_three(d) # part 1 answer
    ans = 1
    for v in t:
        ans *= int(v)
    # print(ans)

    b = bottom_three(d)
    print(b)
    ans_2 = 1
    for v in b:
        if v != '':
            ans_2 *= int(v)
    print(ans_2)
