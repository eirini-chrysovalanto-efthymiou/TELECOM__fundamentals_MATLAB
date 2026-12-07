/* Dot product and transpose with explicit array dimensions. */
#include <stdio.h>

double dot_product(const double a[], const double b[], size_t length)
{
    double result = 0;
    for (size_t i = 0; i < length; ++i) result += a[i] * b[i];
    return result;
}

void transpose_2x3(const double input[2][3], double output[3][2])
{
    for (size_t row = 0; row < 2; ++row)
        for (size_t column = 0; column < 3; ++column)
            output[column][row] = input[row][column];
}

int main(void)
{
    const double a[] = {1, 2, 3}, b[] = {4, 5, 6};
    const double matrix[2][3] = {{1, 2, 3}, {4, 5, 6}};
    double transposed[3][2];
    transpose_2x3(matrix, transposed);
    printf("Dot product: %.2f\n", dot_product(a, b, 3));
    puts("Transpose:");
    for (size_t row = 0; row < 3; ++row)
        printf("%.0f %.0f\n", transposed[row][0], transposed[row][1]);
    return 0;
}
