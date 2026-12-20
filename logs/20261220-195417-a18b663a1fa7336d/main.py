def min_interval(intervals, queries):
    intervals.sort()
    ketqua = []
    for q in queries:
        min_len = float('inf')
        for l, r in intervals:
            if l <= q <= r:
                length = r - l + 1
                if length < min_len:
                    min_len = length
        if min_len == float('inf'):
            ketqua.append(-1)
        else:
            ketqua.append(min_len)
    return ketqua
import ast
intervals = ast.literal_eval(input())
queries = ast.literal_eval(input())
print(min_interval(intervals, queries))