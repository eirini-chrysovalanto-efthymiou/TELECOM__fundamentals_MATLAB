/* Read one finite number per line; optionally create a new summary file. */
#include <ctype.h>
#include <errno.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char **argv)
{
    if (argc < 2 || argc > 3) { fputs("Usage: 08_files input.txt [new-summary.txt]\n", stderr); return 1; }
    FILE *input = fopen(argv[1], "r");
    if (input == NULL) { perror("Input"); return 1; }
    char line[128];
    size_t count = 0;
    double sum = 0;
    int valid = 1;
    while (fgets(line, sizeof line, input) != NULL) {
        char *end;
        if (strchr(line, '\n') == NULL && !feof(input)) { valid = 0; break; }
        errno = 0;
        double value = strtod(line, &end);
        if (end == line || errno == ERANGE || !isfinite(value)) { valid = 0; break; }
        while (isspace((unsigned char)*end)) ++end;
        if (*end != '\0' || !isfinite(sum + value)) { valid = 0; break; }
        sum += value;
        ++count;
    }
    if (ferror(input)) valid = 0;
    fclose(input);
    if (!valid || count == 0) { fputs("Expected nonempty input with one finite number per line\n", stderr); return 1; }
    FILE *output = stdout;
    if (argc == 3) {
        output = fopen(argv[2], "wx"); /* C11 exclusive creation: do not replace existing files. */
        if (output == NULL) { perror("Output"); return 1; }
    }
    int written = fprintf(output, "Count: %zu\nMean: %.6f\n", count, sum / (double)count);
    int close_error = output == stdout ? fflush(output) : fclose(output);
    return written < 0 || close_error != 0 ? 1 : 0;
}
