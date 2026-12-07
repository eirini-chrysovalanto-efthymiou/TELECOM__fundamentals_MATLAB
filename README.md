# Telecommunications and numerical programming fundamentals

My university learning portfolio for numerical programming and telecommunications at the Department of Physics, University of Ioannina. It contains GNU Octave exercises, mathematical notes and small signal simulations.

## Start with the signal example

From the repository folder in GNU Octave:

```matlab
addpath('examples');
result = telecom_demo(true);
```

This creates three figures:

1. 100 Gaussian noise samples, generated as a 10-by-10 matrix and flattened column-wise.
2. One period of a 900 MHz carrier, alongside the same carrier with additive Gaussian noise.
3. A 1 kHz baseband signal sampled at 10 kHz over 100 milliseconds.

The second simulation uses a noise standard deviation of `0.2`. Randomness is seeded for a repeatable demonstration. This is a sampled-signal exercise, not a radio measurement or a full communications link model.

For numerical results without figures:

```matlab
result = telecom_demo(false);
size(result.noise_matrix)        % 10 10
numel(result.baseband_time)      % 1001, including both endpoints
```

## Matrix and loop examples

```matlab
matrices = matrix_basics();
disp(matrices.triangular);
disp(matrices.solution);
```

The example covers concatenation, nested loops, a linear-system solution and interval counts. `count_intervals([0 0.25 0.5 0.75 1])` returns `[1 2 2]`, in the order `(0.75,1]`, `(0.25,0.75]`, `[0,0.25]`.

## Repository guide

| File | Role |
| --- | --- |
| [examples/telecom_demo.m](examples/telecom_demo.m) | Reproducible signal and noise demonstration, with optional figures |
| [examples/matrix_basics.m](examples/matrix_basics.m) | Runnable selection of matrix and loop exercises |
| [examples/count_intervals.m](examples/count_intervals.m) | Element-wise interval classification, including boundary checks |
| [tests/run_tests.m](tests/run_tests.m) | Numerical checks for signals, matrix operations and interval boundaries |
| [telecom_lab_matrices.m](telecom_lab_matrices.m) | Original signal exercises |
| [matrices_code.m](matrices_code.m) | Original matrix study notes and examples |
| [consolidation_of_matrices_theory.m](consolidation_of_matrices_theory.m) | Original consolidation exercises and solutions |
| [basic_functions_guide1.m](basic_functions_guide1.m) | Original function syntax notes |
| [myrand2.m](myrand2.m) | Original random-matrix function |
| [exersises_loops](exersises_loops) | Original loop and interval-counting exercises |
| [Contents](Contents) | Original short contents list |

## Original material and reviewed examples

All original files are retained. Some combine prose with code or contain Octave-specific syntax and are best read section by section rather than executed as whole scripts. The `examples` folder provides consistent entry points.

The reviewed examples address two issues in the original exercises: interval membership needs element-wise AND (`&`) rather than scalar OR (`||`), and the carrier-noise code needs an explicit `0.2` scale to match its stated standard deviation. The original matrix notes also contain an incorrect warning about spaces around `:`: the important distinction is `A(2,:)` (a complete row) versus `A(2:end)` (linear indexing), not whitespace alone.

[The original README](docs/original-README.md) is preserved. These are academic exercises and supporting notes, not a production signal-processing package.

## Run the checks

```sh
octave --no-gui --quiet tests/run_tests.m
```

Checks run without a display and require no extra Octave packages. Plotting is optional and requires a working graphics toolkit. The reviewed examples use MATLAB-compatible syntax, but MATLAB compatibility is not separately verified.
