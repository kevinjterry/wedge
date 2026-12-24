A CLI tool for converting Parquet files to CSV format with DuckDB.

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
