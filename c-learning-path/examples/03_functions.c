/* Small reusable functions and return values. */
#include <stdio.h>

unsigned gcd(unsigned a, unsigned b)
{
    while (b != 0) {
        unsigned remainder = a % b;
        a = b;
        b = remainder;
    }
    return a; /* gcd(0, 0) returns 0 by convention in this exercise. */
}

double polynomial(double x)
{
    return (2.0 * x - 3.0) * x + 1.0; /* Horner form: 2*x*x - 3*x + 1. */
}

int main(void)
{
    printf("gcd(48, 18): %u\n", gcd(48, 18));
    printf("p(2): %.2f\n", polynomial(2.0));
    return 0;
}
