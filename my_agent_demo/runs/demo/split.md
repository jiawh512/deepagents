# Split Manifest

## Train

- `tool_use`: `tests/evals/test_calculator.py::TestCalculator::test_basic_addition`
- `tool_use`: `tests/evals/test_calculator.py::TestCalculator::test_complex_expression`
- `tool_use`: `tests/evals/test_weather.py::TestWeather::test_weather_query`
- `tool_use`: `tests/evals/test_file_ops.py::TestFileOperations::test_write_and_read_file`

## Holdout

- `tool_use`: `tests/evals/test_calculator.py::TestCalculator::test_division`
- `tool_use`: `tests/evals/test_calculator.py::TestCalculator::test_multiplication`
- `tool_use`: `tests/evals/test_weather.py::TestWeather::test_weather_shanghai`
- `tool_use`: `tests/evals/test_file_ops.py::TestFileOperations::test_read_existing_file`
