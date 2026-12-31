import math

def uncertainty(chances):
    # chances: one chance per outcome, adding up to 1
    # return how uncertain the outcome is (0 = you already know)
    # Shannon's entropy
    res = 0
    for i in chances:
        if i > 0:
            res -= i*math.log2(i)
    return res