/* Array traversal, lengths, strings and bounded formatted output. */
#include <math.h>
#include <stdio.h>
#include <string.h>

double array_mean(const double values[], size_t length)
{
    if (length == 0) return NAN;
    double sum = 0.0;
    for (size_t i = 0; i < length; ++i) sum += values[i];
    return sum / (double)length;
}

int main(void)
{
    const double values[] = {2, 4, 6, 8};
    size_t length = sizeof values / sizeof values[0];
    const char name[] = "Physics";
    char label[32];
    int written = snprintf(label, sizeof label, "%s lab", name);
    if (written < 0 || (size_t)written >= sizeof label) return 1;
    printf("Mean: %.2f\n", array_mean(values, length));
    printf("Label: %s | name length: %zu\n", label, strlen(name));
    return 0;
}
