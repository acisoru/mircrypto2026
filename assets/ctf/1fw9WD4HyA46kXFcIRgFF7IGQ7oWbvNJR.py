MASK = 0xffff
KEY_BITS = 14

def f(r, key, i):
    x = (r + key * 257 + (i + 1) * 0x9e37) & MASK
    x ^= ((x << 5) | (x >> 11)) & MASK
    return (x * 0x45d9 + (key ^ (r >> 3)) * 17) & MASK

def encrypt(block, key):
    l, r = block >> 16, block & MASK
    for i in range(5):
        l, r = r, l ^ f(r, key, i)
    return (l << 16) | r

def decrypt(block, key):
    l, r = block >> 16, block & MASK
    for i in reversed(range(5)):
        l, r = r ^ f(l, key, i), l
    return (l << 16) | r
