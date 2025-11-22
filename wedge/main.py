import typer
from typing import Optional
from pathlib import Path
from wedge.convert import parquet_to_csv

app = typer.Typer()


@app.command()
def convert(
    input_path: Path = typer.Argument(
        ..., help="Path to a Parquet file or a directory of Parquet files."
    ),
    output_path: Optional[Path] = typer.Argument(
        None, help="Path to the output CSV file or directory."
    ),
    peek: bool = typer.Option(
        False,
        "--peek",
        "-p",
        help="Display the first N rows of a Parquet file without saving.",
    ),
    lines: int = typer.Option(
        5, "--lines", "-n", min=1, help="Number of rows to display when using --peek."
    ),
    force: bool = typer.Option(
        False, "--force", "-f", help="Force overwrite of existing files."
    ),
):
    """
    A CLI tool for converting Parquet files to CSV (or quickly viewing).
    """
    try:
        if peek:
            typer.echo(f"Peeking at first {lines} rows of {input_path}:")
            parquet_to_csv(str(input_path), None, peek_rows=lines)
        else:
            if output_path is None:
                typer.echo(
                    "Error: Missing argument 'OUTPUT_PATH'. Required unless --peek is used.",
                    err=True,
                )
                raise typer.Exit(code=1)

            typer.echo(f"Converting {input_path} to {output_path}...")
            parquet_to_csv(str(input_path), str(output_path), force_overwrite=force)
            typer.echo(f"Successfully converted {input_path} to {output_path}")

    except (FileNotFoundError, FileExistsError, ValueError, RuntimeError) as e:
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(code=1)
    except Exception as e:
        typer.echo(f"An unexpected error occurred: {e}", err=True)
        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()
