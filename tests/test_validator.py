import pytest
import subprocess
from unittest.mock import patch, MagicMock
from src.validator import HermeticValidator

def test_validator_java_success():
    config = {"env": {"required_java": "17"}}
    validator = HermeticValidator(config)
    
    # Mock subprocess success
    with patch("subprocess.check_output") as mock_sub:
        mock_sub.return_value = b'openjdk version "17.0.7" 2023-04-18'
        validator._check_java_version()
        assert validator.errors == 0
        assert validator.warnings == 0

def test_validator_java_failure():
    config = {"env": {"required_java": "17"}}
    validator = HermeticValidator(config)
    
    # Mock subprocess failure (wrong version)
    with patch("subprocess.check_output") as mock_sub:
        mock_sub.return_value = b'openjdk version "11.0.19" 2023-04-18'
        validator._check_java_version()
        assert validator.errors == 1
        assert "Java version mismatch" in str(validator.errors)

def test_validator_env_vars():
    config = {}
    validator = HermeticValidator(config)
    
    # Ensure it warns about missing common vars
    with patch("os.environ.get", return_value=None):
        validator._check_environment_vars()
        assert validator.warnings > 0

def test_validator_run_overall_success():
    config = {"env": {"required_java": "17"}}
    validator = HermeticValidator(config)
    
    with patch("subprocess.check_output") as mock_sub:
        mock_sub.return_value = b'openjdk version "17.0.7" 2023-04-18'
        success = validator.run()
        assert success is True
        assert validator.errors == 0
