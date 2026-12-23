import os
# int.bit_count needs 3.10+ (the grader's -P flag implies 3.11+); the
# fallback only keeps the script runnable on older local interpreters.
try:
    bc = int.bit_count
except AttributeError:
    def bc(x): return bin(x).count('1')


def prep(n):
    m = (1 << n) - 1
    B = []
    Z = [0]
    for j in range(n):
        a = q = 1 << j
        o = 0
        for i in range(1, n):
            p = (q ^ q << 1 ^ q >> 1) & m ^ o
            a |= p << n * i
            o = q
            q = p
        r = (q ^ q << 1 ^ q >> 1) & m ^ o
        for v, w, f in B:
            if r >> v & 1:
                r ^= w
                a ^= f
        if r:
            v = r.bit_length() - 1
            B = [(u, w ^ r, f ^ a) if w >> v & 1 else (u, w, f) for u, w, f in B]
            B.append((v, r, a))
        else:
            Z += [z ^ a for z in Z]
    return m, B, Z if len(Z) > 1 else None


def main():
    try:
        d = '/input'
        L = os.listdir(d)
        D = '/output'
    except OSError:
        d = 'C:/input'
        L = os.listdir(d)
        D = 'C:/output'
    nm = [x for x in L if x.endswith('.in')][0]
    with open(d + '/' + nm, 'rb') as h:
        T = h.read().split()
    C = {}
    out = []
    k = 1
    for _ in range(int(T[0])):
        n = int(T[k])
        e = k + 1 + n
        b = int(b''.join(T[k + 1:e]), 2)
        k = e
        S = C.get(n)
        if S is None:
            S = C[n] = prep(n)
        m, B, Z = S
        s = n * n - n
        o = q = a = 0
        i = 0
        while s:
            i += n
            p = ((b >> s) ^ q ^ q << 1 ^ q >> 1) & m ^ o
            a |= p << i
            o = q
            q = p
            s -= n
        r = (b ^ q ^ q << 1 ^ q >> 1) & m ^ o
        if r:
            for v, w, f in B:
                if r >> v & 1:
                    r ^= w
                    a ^= f
            if r:
                out.append('-1')
                continue
        out.append(str(min(map(bc, map(a.__xor__, Z))) if Z else bc(a)))
    try:
        os.mkdir(D)
    except OSError:
        pass
    with open(D + '/' + nm[:-3] + '.out', 'w', newline='\n') as h:
        h.write('\n'.join(out) + '\n')


main()
