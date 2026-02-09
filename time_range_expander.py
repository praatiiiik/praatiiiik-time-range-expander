def time_range_expander()-> list:
    _input = input().strip()
    if _input == "":
        return []
    time_values = list(_input.split(","))
    res = set()
    for time in time_values:
        if "-" in time:
            _start, _end = time.split("-")
            start = int(_start)
            end = int(_end)
            for i in range(start, end+1):
                res.add(i)
        else:
            res.add(int(time))
    return sorted(res)


if __name__ == "__main__":
    result = time_range_expander()
    for values in result:
        print(values, end=" ")