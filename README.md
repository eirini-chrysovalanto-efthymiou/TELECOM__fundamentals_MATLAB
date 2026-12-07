# Scientific Programming & Data Analysis Practice

University lab material and supplementary practice in scientific programming and data analysis. The original GNU Octave notes and telecommunications exercises are retained alongside new, organised learning units.

## Learning paths and projects

| Learning path | Scope | Validation |
| --- | --- | --- |
| [C Fundamentals](c-learning-path/README.md) | Eight examples: types, loops, functions, arrays, pointers, structs and files | GCC/Clang compilation, numerical checks and UndefinedBehaviorSanitizer |
| [Python Fundamentals & Data Analysis](python-learning-path/README.md) | Ten units, NumPy, Pandas, charts and a retail-data case | Executed examples and numerical/data checks |
| [SQL Fundamentals & Retail Analytics](sql-learning-path/README.md) | Ten units, joins, CTEs, windows and transactions | SQLite checks plus a separate [MySQL 8.4 comparison](sql-learning-path/mysql/README.md) |
| [BI Foundations](bi-learning-path/README.md) | ETL, star schema, KPIs, Power Query, DAX and Tableau study material | Python/SQLite model checked; native Power BI/Tableau reports still require desktop validation |
| [GNU Octave laboratory examples](#gnu-octave-signal-example) | Matrices, complex numbers, signals, noise and link budget | Numerical checks in GNU Octave |

For a complete Python and SQL project, see **[SignalScope — Wi-Fi quality explorer](projects/signalscope/README.md)**. It turns a synthetic measurement CSV into a SQLite database and an interactive offline dashboard, with tests and an attributed open-source helper.

## GNU Octave signal example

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

## More introductory lab topics

New practice examples cover complex arithmetic, frequency and wavelength conversions, and a basic power budget. They revisit introductory lab topics; the values below are worked examples, not measurements.

```matlab
addpath('examples');
practice = lab1_topics_demo();
z = complex_number_basics(4 + 6i, 2 - 5i);
wavelength_m = frequency_to_wavelength([100e6 300e6]); % [3 1] metres
frequency_hz = wavelength_to_frequency(10 / 100);     % 10 cm -> 3 GHz
budget = link_budget(1, 0, 0, 0, 30, 0);              % 0 dBm = 1 mW
```

| File | What it covers |
| --- | --- |
| [complex_number_basics.m](examples/complex_number_basics.m) | Addition, subtraction, multiplication, division, conjugate, magnitude and phase |
| [frequency_to_wavelength.m](examples/frequency_to_wavelength.m) | `lambda = c / f`, with frequency in Hz and wavelength in metres |
| [wavelength_to_frequency.m](examples/wavelength_to_frequency.m) | The inverse conversion; supports scalar or vector inputs |
| [link_budget.m](examples/link_budget.m) | Watts to dBm, antenna gains, cable/path losses, received power in dBm and mW |
| [lab1_topics_demo.m](examples/lab1_topics_demo.m) | One entry point with labelled results and a frequency table |
| [Greek study notes](docs/lab1-notes-el.md) | Formulas, units and a short explanation of each example |

The conversions use the lab approximation `c = 3e8 m/s` for propagation in vacuum. For the power budget, arguments are transmit power in watts, transmit and receive gains in dB, then transmit, path and receive losses in dB. Losses are entered as positive numbers and subtracted. A phase of zero amplitude is reported as `NaN` because it is undefined.

## Repository guide

| File | Role |
| --- | --- |
| [examples/telecom_demo.m](examples/telecom_demo.m) | Reproducible signal and noise demonstration, with optional figures |
| [examples/matrix_basics.m](examples/matrix_basics.m) | Runnable selection of matrix and loop exercises |
| [examples/count_intervals.m](examples/count_intervals.m) | Element-wise interval classification, including boundary checks |
| [tests/run_tests.m](tests/run_tests.m) | Entry point for all numerical checks |
| [tests/test_lab1_topics.m](tests/test_lab1_topics.m) | Known-value, unit-conversion and invalid-input checks for the new examples |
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
