/* Conditions, for, while and do-while. */
#include <stdio.h>

int digit_count(unsigned value)
{
    int count = 0;
    do { ++count; value /= 10; } while (value != 0);
    return count;
}

int main(void)
{
    int total = 0;
    for (int n = 1; n <= 10; ++n) {
        if (n % 2 == 0) total += n;
    }
    unsigned countdown = 3;
    while (countdown > 0) {
        printf("%u ", countdown);
        --countdown;
    }
    printf("\nEven sum: %d\n", total);
    printf("Digits in 0: %d | digits in 2026: %d\n", digit_count(0), digit_count(2026));
    return 0;
}
