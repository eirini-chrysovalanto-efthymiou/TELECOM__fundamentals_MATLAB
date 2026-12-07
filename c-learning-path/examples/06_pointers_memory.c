/* Pointer arguments, dynamic allocation, ownership and free. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

void swap_ints(int *a, int *b)
{
    int temporary = *a;
    *a = *b;
    *b = temporary;
}

double *scaled_copy(const double values[], size_t length, double scale)
{
    if (length == 0 || length > SIZE_MAX / sizeof(double)) return NULL;
    double *copy = malloc(length * sizeof *copy);
    if (copy == NULL) return NULL;
    for (size_t i = 0; i < length; ++i) copy[i] = values[i] * scale;
    return copy; /* The caller owns this allocation and must free it. */
}

int main(void)
{
    int a = 3, b = 7;
    swap_ints(&a, &b);
    const double source[] = {1, 2, 3};
    double *copy = scaled_copy(source, 3, 2.0);
    if (copy == NULL) { fputs("Allocation failed\n", stderr); return EXIT_FAILURE; }
    printf("Swapped: %d %d\nScaled: %.0f %.0f %.0f\n", a, b, copy[0], copy[1], copy[2]);
    free(copy);
    return EXIT_SUCCESS;
}
