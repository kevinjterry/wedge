import duckdb
import os
from typing import Optional
from rich.console import Console
from rich.table import Table


def parquet_to_csv(
    input_filepath: str,
    output_filepath: Optional[str] = None,
    peek_rows: Optional[int] = None,
    force_overwrite: bool = False,
):
    """
    Converts a Parquet file to a CSV file using DuckDB.
    If peek_rows is specified, it will display the first N rows without saving.
    """
    if not os.path.exists(input_filepath):
        raise FileNotFoundError(f"Input file not found: {input_filepath}")

    if not input_filepath.lower().endswith((".parquet", ".parq")):
        raise ValueError(f"Input file is not a Parquet file: {input_filepath}")

    if peek_rows is not None:
        conn = duckdb.connect(database=":memory:")
        query = f"SELECT * FROM '{input_filepath}' LIMIT {peek_rows}"
        df = conn.execute(query).fetchdf()

        console = Console()

        # Logic to truncate columns (if they're wider than terminal width)
        max_width = console.width
        current_width = 4  # Start with estimate for borders (left + right)
        columns_to_show = []

        for col in df.columns:
            col_len = len(col)
            # Check max length of data in this column for the sampled rows
            max_val_len = 0
            if len(df) > 0:
                # Convert to string first to handle all types safely
                max_val_len = df[col].astype(str).map(len).max()

            # Estimate padding (1+1) + border (1) = 3 chars per column
            estimated_col_width = max(col_len, max_val_len) + 3

            if current_width + estimated_col_width > max_width:
                if not columns_to_show:
                    columns_to_show.append(col)
                break

            columns_to_show.append(col)
            current_width += estimated_col_width

        table = Table(show_header=True, header_style="bold cyan")

        for col in columns_to_show:
            table.add_column(col)

        if len(columns_to_show) < len(df.columns):
            table.add_column("...")

        for _, row in df.iterrows():
            row_data = [str(row[col]) for col in columns_to_show]
            if len(columns_to_show) < len(df.columns):
                row_data.append("...")
            table.add_row(*row_data)

        console.print(table)

        if len(columns_to_show) < len(df.columns):
            hidden_count = len(df.columns) - len(columns_to_show)
            console.print(
                f"[yellow]Note: {hidden_count} columns hidden to fit terminal width.[/yellow]"
            )
        conn.close()

        return

    if output_filepath is None:
        raise ValueError("Output file path is required for conversion.")

    if os.path.exists(output_filepath) and not force_overwrite:
        raise FileExistsError(
            f"Output file already exists: {output_filepath}. Use --force to overwrite."
        )

    try:
        conn = duckdb.connect(database=":memory:")
        conn.execute(
            f"COPY (SELECT * FROM '{input_filepath}') TO '{output_filepath}' (HEADER, DELIMITER ',')"
        )
        conn.close()
    except Exception as e:
        raise RuntimeError(
            f"Error converting {input_filepath} to {output_filepath}: {e}"
        )
