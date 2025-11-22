from typer.testing import CliRunner
from wedge.main import app
import pytest
import pandas as pd

runner = CliRunner()


@pytest.fixture
def sample_parquet_file(tmp_path):
    df = pd.DataFrame({"col1": [1, 2, 3], "col2": ["a", "b", "c"]})
    parquet_path = tmp_path / "test.parquet"
    df.to_parquet(parquet_path)
    return parquet_path


def test_convert_single_file_success(sample_parquet_file, tmp_path):
    output_csv = tmp_path / "output.csv"
    result = runner.invoke(app, [str(sample_parquet_file), str(output_csv)])
    assert "Successfully converted" in result.stdout
    assert output_csv.exists()
    df = pd.read_csv(output_csv)
    assert df.shape == (3, 2)
    assert list(df.columns) == ["col1", "col2"]


def test_peek_option(sample_parquet_file):
    result = runner.invoke(app, [str(sample_parquet_file), "--peek", "--lines", "2"])
    output = result.stdout + result.stderr
    assert "Peeking at first 2 rows" in output
    assert "col1" in output
    assert "1" in output
    assert "2" in output
    assert "3    c" not in output


def test_peek_default(sample_parquet_file):
    # Verify default peek value is 5
    result = runner.invoke(app, [str(sample_parquet_file), "--peek"])
    output = result.stdout + result.stderr
    assert "Peeking at first 5 rows" in output
    assert "col1" in output
    assert "1" in output
    assert "2" in output
    assert "3" in output


def test_missing_output_path(sample_parquet_file):
    result = runner.invoke(app, [str(sample_parquet_file)])
    output = result.stdout + result.stderr
    assert "Error: Missing argument 'OUTPUT_PATH'" in output


def test_file_not_found():
    result = runner.invoke(app, ["non_existent.parquet", "output.csv"])
    output = result.stdout + result.stderr
    assert "Error: Input file not found" in output


def test_output_file_exists_no_force(sample_parquet_file, tmp_path):
    output_csv = tmp_path / "output.csv"
    output_csv.touch()
    result = runner.invoke(app, [str(sample_parquet_file), str(output_csv)])
    output = result.stdout + result.stderr
    assert "Error: Output file already exists" in output


def test_output_file_exists_with_force(sample_parquet_file, tmp_path):
    output_csv = tmp_path / "output.csv"
    output_csv.touch()
    result = runner.invoke(app, [str(sample_parquet_file), str(output_csv), "--force"])
    assert "Successfully converted" in result.stdout
    assert output_csv.exists()
    df = pd.read_csv(output_csv)
    assert df.shape == (3, 2)


def test_invalid_input_file_type(tmp_path):
    invalid_file = tmp_path / "test.txt"
    invalid_file.write_text("not a parquet file")
    output_csv = tmp_path / "output.csv"
    result = runner.invoke(app, [str(invalid_file), str(output_csv)])
    output = result.stdout + result.stderr
    assert "Error: Input file is not a Parquet file" in output
