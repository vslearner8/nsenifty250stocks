from pathlib import Path
 
BASE_DIR = Path(__file__).resolve().parent.parent
 
DATA_DIR = BASE_DIR / "data"
 
BHAVCOPY_DIR = DATA_DIR/"bhavcopy"
REPORT_DIR = DATA_DIR/"reports"
DATABASE_DIR = DATA_DIR / "database"
LOG_DIR=BASE_DIR/"logs"
DB_PATH=BASE_DIR/"data/database/nse_history.db"
 
DB_FILE = DATABASE_DIR / "nse_history.db"
 
BHAVCOPY_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)
DATABASE_DIR.mkdir(parents=True, exist_ok=True)

