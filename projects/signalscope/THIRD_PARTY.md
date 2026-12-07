# Third-party code and inspiration

## csvs-to-sqlite

- Project: https://github.com/simonw/csvs-to-sqlite
- Author: Simon Willison and contributors
- License: Apache License 2.0; full text in [licenses/Apache-2.0.txt](licenses/Apache-2.0.txt).
- Source revision reviewed: `33b79ed80a688ceae4486ebdcca28ae689f54c03`.
- Source file: https://github.com/simonw/csvs-to-sqlite/blob/33b79ed80a688ceae4486ebdcca28ae689f54c03/csvs_to_sqlite/utils.py
- Adapted function: `table_exists`, now in `signalscope/storage.py`.
- Changes: return an explicit boolean and use a single-quoted SQL string literal. The parameterized query structure is retained.

The upstream CSV-to-SQLite command-line workflow also informed the project idea. No other upstream source files or datasets are included. No root NOTICE file was present in the upstream repository listing reviewed at this revision. The upstream source helper has no inline copyright notice to preserve; authorship is credited above.
