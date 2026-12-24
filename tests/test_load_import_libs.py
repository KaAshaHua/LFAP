_NO_ERRORS = 0

"""
    Run all tests: uv run pytest tests/test_load_import_libs.py
    Run only one test: uv run pytest tests/test_load_import_libs.py::<test_function>
"""

def test_load_clipy():
    error = 0

    try:
        import clipy
    except Exception:
        error += 1

    assert error == _NO_ERRORS
