<pre>
▗▖ ▗▖▗▄▄▄▖▗▄▄▄   ▗▄▄▖▗▄▄▄▖
▐▌ ▐▌▐▌   ▐▌  █ ▐▌   ▐▌   
▐▌ ▐▌▐▛▀▀▘▐▌  █ ▐▌▝▜▌▐▛▀▀▘
▐▙█▟▌▐▙▄▄▖▐▙▄▄▀ ▝▚▄▞▘▐▙▄▄▖
</pre>

A command-line interface (CLI) tool for efficiently converting Parquet files to CSV format using DuckDB.

## Installation

First, install `uv` if you haven't already:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
# or
pip install uv
```

Then, set up the project:

```bash
uv venv
source .venv/bin/activate
uv pip install -e .
```

## Usage

Run the tool using the `wedge` command:

```bash
wedge --help
```

## Examples

### Convert to CSV

Convert a single Parquet file to a CSV file.

```bash
wedge input.parquet output.csv
```

<!-- Add screenshot of conversion output here -->

### Peek at Data

View the first 5 rows (default) of a Parquet file without saving.

```bash
wedge input.parquet --peek
```

![alt text](image.png)

### Custom Peek

View a specific number of rows (e.g., 10).

```bash
wedge input.parquet --peek --lines 10
```

![alt text](image-1.png)
