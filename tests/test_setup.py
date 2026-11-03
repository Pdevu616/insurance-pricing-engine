"""Verify the package is installed and configured correctly."""
from pricing import config


def test_package_imports():
    import pricing

    assert pricing is not None


def test_project_root_is_correct():
    assert (config.PROJECT_ROOT / "pyproject.toml").exists()


def test_data_directories_exist():
    assert config.DATA_RAW.is_dir()
    assert config.DATA_PROCESSED.is_dir()


def test_constants_are_sane():
    assert config.RANDOM_SEED == 42
    assert 0 < config.TEST_SIZE < 1