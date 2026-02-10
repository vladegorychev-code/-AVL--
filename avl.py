class N:
    def __init__(self, k):
        self.k = k
        self.l = None
        self.r = None
        self.h = 1


class AVL:
    def __init__(self):
        self.rt = None

    def ht(self, n):
        return n.h if n else 0

    def b(self, n):
        return self.ht(n.l) - self.ht(n.r) if n else 0

    def up(self, n):
        n.h = 1 + max(self.ht(n.l), self.ht(n.r))

    def rr(self, y):
        x = y.l
        t = x.r
        x.r = y
        y.l = t
        self.up(y)
        self.up(x)
        return x

    def rl(self, x):
        y = x.r
        t = y.l
        y.l = x
        x.r = t
        self.up(x)
        self.up(y)
        return y

    def ins(self, n, k):
        if not n:
            return N(k)

        if k < n.k:
            n.l = self.ins(n.l, k)
        elif k > n.k:
            n.r = self.ins(n.r, k)
        else:
            return n

        self.up(n)
        bal = self.b(n)

        if bal > 1:
            if k < n.l.k:
                return self.rr(n)
            else:
                n.l = self.rl(n.l)
                return self.rr(n)

        if bal < -1:
            if k > n.r.k:
                return self.rl(n)
            else:
                n.r = self.rr(n.r)
                return self.rl(n)

        return n

    def add(self, k):
        self.rt = self.ins(self.rt, k)

    def pr(self, n, l=0):
        if n:
            self.pr(n.r, l + 1)
            print('  ' * l + str(n.k))
            self.pr(n.l, l + 1)

    def io(self, n, r):
        if n:
            self.io(n.l, r)
            r.append(n.k)
            self.io(n.r, r)


def fh(n):
    if n <= 1:
        return n
    return fh(n - 1) + fh(n - 2) + 1


if __name__ == '__main__':
    print('AVL tree\n')
    print('Def: AVL - самобалансирующееся BST где |h_left - h_right| <= 1')
    print('Отличия от BST: BST может вырождаться в список O(n), AVL гарантирует O(log n)')
    print('Формула высоты: N(h) = N(h-1) + N(h-2) + 1, макс высота h <= 1.44*log2(n)\n')

    print('h | nodes')
    for h in range(8):
        print(f'{h} | {fh(h)}')

    print('\nBalance demo:')
    a = AVL()
    v = [10, 20, 30, 40, 50, 25]

    for i in v:
        print(f'\nadd {i}:')
        a.add(i)
        a.pr(a.rt)

    print('\nsorted:')
    r = []
    a.io(a.rt, r)
    print(r)

    print(f'\nheight: {a.ht(a.rt)}')
    print(f'balance: {a.b(a.rt)}')