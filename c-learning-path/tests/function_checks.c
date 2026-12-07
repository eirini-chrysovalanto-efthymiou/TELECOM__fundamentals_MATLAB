#include <assert.h>
#include <math.h>
#include <string.h>

/* Import the real example functions; rename only their demonstration entry points. */
#define main demo01_main
#include "../examples/01_types_io.c"
#undef main
#define main demo02_main
#include "../examples/02_conditions_loops.c"
#undef main
#define main demo03_main
#include "../examples/03_functions.c"
#undef main
#define main demo04_main
#include "../examples/04_arrays_strings.c"
#undef main
#define main demo05_main
#include "../examples/05_vectors_matrices.c"
#undef main
#define main demo06_main
#include "../examples/06_pointers_memory.c"
#undef main
#define main demo07_main
#include "../examples/07_structs.c"
#undef main

int main(void)
{
    double parsed = 0;
    assert(parse_number(" -2.5 ", &parsed) && parsed == -2.5);
    assert(!parse_number("NaN", &parsed));
    assert(digit_count(0) == 1 && digit_count(100) == 3);
    assert(gcd(0, 7) == 7 && gcd(0, 0) == 0 && gcd(48, 18) == 6);
    assert(polynomial(0) == 1 && polynomial(2) == 3);
    const double values[] = {2, 4, 6};
    assert(array_mean(values, 3) == 4 && isnan(array_mean(values, 0)));
    assert(dot_product(values, values, 3) == 56);
    assert(dot_product(values, values, 0) == 0);
    const double matrix[2][3] = {{1, 2, 3}, {4, 5, 6}};
    double transposed[3][2];
    transpose_2x3(matrix, transposed);
    assert(transposed[0][1] == 4 && transposed[2][0] == 3);
    int a = 1, b = 2;
    swap_ints(&a, &b);
    assert(a == 2 && b == 1);
    swap_ints(&a, &a);
    assert(a == 2);
    double *copy = scaled_copy(values, 3, 0.5);
    assert(copy != NULL && copy[0] == 1 && copy[2] == 3 && values[0] == 2);
    free(copy);
    assert(scaled_copy(values, 0, 1) == NULL);
    assert(scaled_copy(values, SIZE_MAX, 1) == NULL);
    const Measurement measurements[] = {{1, 2}, {2, 4}};
    assert(measurement_mean(measurements, 2) == 3);
    assert(isnan(measurement_mean(measurements, 0)));
    puts("Function checks passed");
    return 0;
}
