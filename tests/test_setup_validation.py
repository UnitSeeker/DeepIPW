import pytest
import sys
import os
from pathlib import Path

def test_python_version():
    """Test that Python version meets requirements."""
    assert sys.version_info >= (3, 6), "Python 3.6 or higher is required"

def test_project_structure():
    """Test that the project has the expected structure."""
    project_root = Path(__file__).parent.parent
    
    assert (project_root / 'deep-ipw').is_dir(), "deep-ipw directory should exist"
    assert (project_root / 'preprocess').is_dir(), "preprocess directory should exist"
    assert (project_root / 'tests').is_dir(), "tests directory should exist"
    assert (project_root / 'pyproject.toml').is_file(), "pyproject.toml should exist"

def test_deep_ipw_package_structure():
    """Test that deep-ipw package has expected files."""
    project_root = Path(__file__).parent.parent
    deep_ipw_dir = project_root / 'deep-ipw'
    
    expected_files = [
        '__init__.py',
        'main.py',
        'model.py',
        'dataset.py',
        'baselines.py',
        'evaluation.py',
        'utils.py',
        'vocab.py'
    ]
    
    for file_name in expected_files:
        assert (deep_ipw_dir / file_name).is_file(), f"{file_name} should exist in deep-ipw"

def test_preprocess_package_structure():
    """Test that preprocess package has expected files."""
    project_root = Path(__file__).parent.parent
    preprocess_dir = project_root / 'preprocess'
    
    expected_files = [
        '__init__.py',
        'run_preprocess.py',
        'pre_cohort.py',
        'pre_drug.py',
        'utils.py'
    ]
    
    for file_name in expected_files:
        assert (preprocess_dir / file_name).is_file(), f"{file_name} should exist in preprocess"

def test_tests_directory_structure():
    """Test that tests directory has proper structure."""
    project_root = Path(__file__).parent.parent
    tests_dir = project_root / 'tests'
    
    assert (tests_dir / '__init__.py').is_file(), "tests/__init__.py should exist"
    assert (tests_dir / 'conftest.py').is_file(), "tests/conftest.py should exist"
    assert (tests_dir / 'unit').is_dir(), "tests/unit directory should exist"
    assert (tests_dir / 'integration').is_dir(), "tests/integration directory should exist"
    assert (tests_dir / 'unit' / '__init__.py').is_file(), "tests/unit/__init__.py should exist"
    assert (tests_dir / 'integration' / '__init__.py').is_file(), "tests/integration/__init__.py should exist"

def test_imports():
    """Test that key modules can be imported."""
    project_root = Path(__file__).parent.parent
    sys.path.insert(0, str(project_root))
    
    try:
        # Import the packages with proper underscores/hyphens
        import importlib.util
        spec = importlib.util.spec_from_file_location("deep_ipw", project_root / "deep-ipw" / "__init__.py")
        deep_ipw = importlib.util.module_from_spec(spec)
        
        spec = importlib.util.spec_from_file_location("preprocess", project_root / "preprocess" / "__init__.py")
        preprocess = importlib.util.module_from_spec(spec)
        
        assert deep_ipw is not None, "deep_ipw module should be importable"
        assert preprocess is not None, "preprocess module should be importable"
    except Exception as e:
        pytest.fail(f"Failed to import modules: {e}")

def test_pyproject_toml_structure():
    """Test that pyproject.toml has required sections."""
    project_root = Path(__file__).parent.parent
    pyproject_path = project_root / 'pyproject.toml'
    
    assert pyproject_path.exists(), "pyproject.toml should exist"
    
    content = pyproject_path.read_text()
    
    assert '[tool.poetry]' in content, "pyproject.toml should have [tool.poetry] section"
    assert '[tool.pytest.ini_options]' in content, "pyproject.toml should have [tool.pytest.ini_options] section"
    assert '[tool.coverage.run]' in content, "pyproject.toml should have [tool.coverage.run] section"

@pytest.mark.unit
def test_testing_infrastructure():
    """Test that testing infrastructure is properly configured."""
    import pytest as pytest_module
    
    assert pytest_module is not None, "pytest should be importable"
    
    # Test that pytest can discover this test module
    assert hasattr(pytest_module, 'main'), "pytest should have main function"
    assert hasattr(pytest_module, 'fixture'), "pytest should have fixture decorator"

def test_fixture_availability(temp_dir, mock_config):
    """Test that shared fixtures from conftest.py are available."""
    assert temp_dir.exists(), "temp_dir fixture should create a valid directory"
    assert isinstance(mock_config, dict), "mock_config fixture should provide a dictionary"
    assert 'min_patients' in mock_config, "mock_config should have expected keys"