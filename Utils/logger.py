import logging
import os
from datetime import datetime, timezone

LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)


EXPORT_RECORDS_FILE = os.path.join(LOG_DIR, "export_records.txt")

def _ensure_export_records_header():
    if not os.path.exists(EXPORT_RECORDS_FILE) or os.path.getsize(EXPORT_RECORDS_FILE) == 0:
        with open(EXPORT_RECORDS_FILE, "a", encoding="utf-8") as f:
            f.write("export_path,export_date_iso,batch_size,half_flag,int8_flag\n")

def append_export_record(export_path: str, batch_size: str, half_flag: bool, int8_flag: bool):
    _ensure_export_records_header()
    export_date = datetime.now(timezone.utc).isoformat()
    line = f"{export_path},{export_date},{batch_size},{int(half_flag)},{int(int8_flag)}\n"
    with open(EXPORT_RECORDS_FILE, "a", encoding="utf-8") as f:
        f.write(line)



log_file = os.path.join(LOG_DIR, f"{datetime.now():%Y-%m-%d}.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler(log_file, encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("fine_tuner")
