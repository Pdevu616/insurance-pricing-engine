"""

Central Configuration: paths, constants and column names

"""

from pathlib import Path

PROJECT_ROOT= Path(__file__).resolve().parents[2]


DATA_RAW = PROJECT_ROOT / "data" / "raw"
DATA_PROCESSED = PROJECT_ROOT / "data" / "processed"
MONITORING_DIR = PROJECT_ROOT / "monitoring"

for _dir in (DATA_RAW, DATA_PROCESSED, MONITORING_DIR):
    _dir.mkdir(parents=True, exist_ok=True)

# OpenML dataset IDs for freMTPL2
FREQ_DATA_ID = 41214
SEV_DATA_ID = 41215

# Reproducibility
RANDOM_SEED = 42
TEST_SIZE = 0.2

# Key columns
ID_COL = "IDpol"
EXPOSURE_COL = "Exposure"
CLAIM_COUNT_COL = "ClaimNb"
CLAIM_AMOUNT_COL = "ClaimAmount"