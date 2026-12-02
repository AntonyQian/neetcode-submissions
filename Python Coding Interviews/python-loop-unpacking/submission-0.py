from typing import List, Tuple

def total_area(rects: List[Tuple[int,int]]) -> int:
    sum = 0
    for width, height in rects:
        sum = sum + (width * height)
    return sum
