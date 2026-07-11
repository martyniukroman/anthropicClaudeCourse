from decimal import Decimal, getcontext
import math


def greeting():
    print("Hi there!")


def calculate_pi_to_9th_digit():
    """
    Calculate pi to the 9th decimal digit using the Chudnovsky algorithm.
    Returns: π as a string rounded to 9 decimal places (3.141592654)
    """
    # Set precision high enough for accurate calculation
    getcontext().prec = 50
    
    def factorial(n):
        """Calculate factorial of n"""
        if n == 0 or n == 1:
            return 1
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
    
    def chudnovsky_algorithm(iterations=3):
        """
        Chudnovsky algorithm for calculating pi.
        Only need a few iterations for 9 decimal places.
        """
        getcontext().prec = 50
        C = 426880 * Decimal(10005).sqrt()
        K = Decimal(6)
        M = Decimal(1)
        X = Decimal(1)
        L = Decimal(13591409)
        S = Decimal(13591409)
        
        for i in range(1, iterations):
            M = M * (K ** 3 - 16 * K) / ((i) ** 3)
            K += 12
            L += 545140134
            X *= -262537412640768000
            S += Decimal(M * L) / X
        
        pi = C / S
        return pi
    
    # Calculate pi using the Chudnovsky algorithm
    pi_value = chudnovsky_algorithm(3)
    
    # Round to 9 decimal places
    pi_rounded = round(float(pi_value), 9)
    

    print(f"{pi_rounded}")

    return pi_rounded


def get_pi_string():
    """
    Returns pi as a string to the 9th decimal digit: "3.141592654"
    """
    return f"{calculate_pi_to_9th_digit():.9f}"