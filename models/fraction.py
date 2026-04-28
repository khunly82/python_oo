class Fraction:
    def __init__(self, n, d):
        self.__n = n
        if d == 0: raise ValueError()
        self.__d = d

    def __str__(self):
        return str(self.__n / self.__d)
    
    def __add__(self, other: "Fraction"):
        n = self.__n * other.__d + other.__n * self.__d
        d = self.__d * other.__d
        return Fraction(n, d)
    
    def __radd__(self, other: float) -> float:
        return self.__n / self.__d + other
    