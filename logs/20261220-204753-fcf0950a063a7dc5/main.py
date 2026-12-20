from collections import Counter
def find_lhs(arr):  
    counts = Counter(arr)
    max_length = 0       
    for num in counts:      
        if num + 1 in counts:          
            current_length = counts[num] + counts[num + 1]
            if current_length > max_length:
                max_length = current_length                
              return max_length
try:
    line = input().strip()
    if line:
        arr = list(map(int, line.split()))
        print(find_lhs(arr))
    else:
        print(0)
except EOFError:
    print(0)
