import pytest
import tempfile
import shutil
import os
from pathlib import Path

try:
    import pandas as pd
    HAS_PANDAS = True
except ImportError:
    pd = None
    HAS_PANDAS = False

try:
    import numpy as np
    HAS_NUMPY = True
except ImportError:
    np = None
    HAS_NUMPY = False

@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path)

@pytest.fixture
def sample_cohort_data():
    """Generate sample cohort data for testing."""
    if not HAS_PANDAS:
        pytest.skip("pandas not available")
    return pd.DataFrame({
        'ENROLID': [1000560, 1103314, 1154343],
        'Index_date': ['03/25/2012', '04/15/2012', '05/10/2012'],
        'DTSTART': ['01/01/2012', '02/01/2012', '03/01/2012'],
        'DTEND': ['12/31/2012', '12/31/2012', '12/31/2012']
    })

@pytest.fixture
def sample_drug_data():
    """Generate sample drug prescription data for testing."""
    if not HAS_PANDAS:
        pytest.skip("pandas not available")
    return pd.DataFrame({
        'ENROLID': [1000560, 1000560, 1103314],
        'NDCNUM': ['12345678901', '23456789012', '34567890123'],
        'SVCDATE': ['03/30/2012', '04/10/2012', '04/20/2012'],
        'DAYSUPP': [30, 60, 90]
    })

@pytest.fixture
def sample_inpatient_data():
    """Generate sample inpatient admission data for testing."""
    if not HAS_PANDAS:
        pytest.skip("pandas not available")
    return pd.DataFrame({
        'ENROLID': [1000560, 1103314],
        'DX1': ['I20.9', 'I25.10'],
        'DX2': ['', 'E11.9'],
        'DXVER': ['0', '0'],
        'ADMDATE': ['03/25/2012', '04/15/2012'],
        'Days': [3, 5]
    })

@pytest.fixture
def sample_outpatient_data():
    """Generate sample outpatient visit data for testing."""
    if not HAS_PANDAS:
        pytest.skip("pandas not available")
    return pd.DataFrame({
        'ENROLID': [1000560, 1103314, 1154343],
        'DX1': ['I20.0', 'I25.9', 'I21.9'],
        'DX2': ['', 'E11.9', ''],
        'DXVER': ['0', '0', '0'],
        'SVCDATE': ['03/26/2012', '04/16/2012', '05/11/2012']
    })

@pytest.fixture
def sample_demo_data():
    """Generate sample demographic data for testing."""
    if not HAS_PANDAS:
        pytest.skip("pandas not available")
    return pd.DataFrame({
        'ENROLID': [1000560, 1103314, 1154343],
        'DOBYR': [1960, 1955, 1970],
        'SEX': [1, 2, 1]
    })

@pytest.fixture
def mock_config():
    """Mock configuration dictionary for testing."""
    return {
        'min_patients': 10,
        'min_prescription': 2,
        'time_interval': 240,
        'followup': 60,
        'baseline': 10,
        'input_data': '/mock/data/path',
        'save_cohort_all': '/mock/save/path'
    }

@pytest.fixture
def numpy_arrays():
    """Generate sample numpy arrays for testing."""
    if not HAS_NUMPY:
        pytest.skip("numpy not available")
    return {
        'features': np.random.rand(100, 50),
        'labels': np.random.randint(0, 2, 100),
        'weights': np.random.rand(100)
    }

@pytest.fixture
def mock_pickle_data(temp_dir):
    """Create mock pickle files for testing."""
    import pickle
    
    atc2drug = {'A': ['drug1', 'drug2'], 'B': ['drug3', 'drug4']}
    drug2atc = {'drug1': 'A', 'drug2': 'A', 'drug3': 'B', 'drug4': 'B'}
    
    atc2drug_path = temp_dir / 'ATC2DRUG.pkl'
    drug2atc_path = temp_dir / 'DRUG2ATC.pkl'
    
    with open(atc2drug_path, 'wb') as f:
        pickle.dump(atc2drug, f)
    
    with open(drug2atc_path, 'wb') as f:
        pickle.dump(drug2atc, f)
    
    return {
        'atc2drug_path': atc2drug_path,
        'drug2atc_path': drug2atc_path,
        'atc2drug': atc2drug,
        'drug2atc': drug2atc
    }

@pytest.fixture
def mock_environment():
    """Mock environment variables for testing."""
    original_env = os.environ.copy()
    test_env = {
        'CUDA_VISIBLE_DEVICES': '0',
        'PYTHONPATH': '/workspace'
    }
    os.environ.update(test_env)
    yield test_env
    os.environ.clear()
    os.environ.update(original_env)