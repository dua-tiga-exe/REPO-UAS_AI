class MembershipFunction:

    @staticmethod
    def triangle(x, a, b, c):
        if x <= a or x >= c:
            return 0.0
        if a < x <= b:
            return (x - a) / (b - a)
        return (c - x) / (c - b)

    @staticmethod
    def trapezoid(x, a, b, c, d):
        # Left shoulder
        if a == b and x <= b:
            return 1.0
        # Right shoulder
        if c == d and x >= c:
            return 1.0

        if x <= a or x >= d:
            return 0.0
        if b <= x <= c:
            return 1.0
        if a < x < b:
            return (x - a) / (b - a)
        return (d - x) / (d - c)
