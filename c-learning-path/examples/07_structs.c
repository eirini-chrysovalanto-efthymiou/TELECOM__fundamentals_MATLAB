/* A struct groups the identifier and value of one measurement. */
#include <stdio.h>
#include <math.h>

typedef struct {
    int id;
    double value;
} Measurement;

double measurement_mean(const Measurement samples[], size_t length)
{
    double sum = 0;
    for (size_t i = 0; i < length; ++i) sum += samples[i].value;
    return length == 0 ? NAN : sum / (double)length;
}

int main(void)
{
    const Measurement samples[] = {{1, 2.5}, {2, 3.5}, {3, 6.0}};
    for (size_t i = 0; i < 3; ++i)
        printf("Sample %d: %.2f\n", samples[i].id, samples[i].value);
    printf("Measurement mean: %.2f\n", measurement_mean(samples, 3));
    return 0;
}
