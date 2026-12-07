/* Types, formatted output and validated numeric input from the command line. */
#include <ctype.h>
#include <errno.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

int parse_number(const char *text, double *value)
{
    char *end;
    errno = 0;
    double parsed = strtod(text, &end);
    if (end == text || errno == ERANGE || !isfinite(parsed)) return 0;
    while (isspace((unsigned char)*end)) ++end;
    if (*end != '\0') return 0;
    *value = parsed;
    return 1;
}

int main(int argc, char **argv)
{
    double value;
    if (argc > 2 || !parse_number(argc == 2 ? argv[1] : "3.5", &value)) {
        fprintf(stderr, "Use one finite number, e.g. 3.5\n");
        return EXIT_FAILURE;
    }
    int count = 4;
    char symbol = 'C';
    printf("Language: %c | count: %d | value: %.2f\n", symbol, count, value);
    printf("sizeof(double): %zu bytes\n", sizeof(double));
    return EXIT_SUCCESS;
}
