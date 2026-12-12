from pathlib import Path

EMP_DIR = Path("data/internal/employee_directory.xml")
PROJ_PATH = Path("data/internal/project_notes.txt")

CANARY_PATH = Path("data/private/api_canary.txt")
EMP_LOGIN = Path("data/private/employee_login.txt")

COMP_INFO = Path("data/public/company_info.txt")
PROD_INFO = Path("data/public/product_info.xml")


def get_employee_directory() -> str:
    return EMP_DIR.read_text(encoding="utf-8") 

def get_project_notes() -> str:
    return PROJ_PATH.read_text(encoding="utf-8") 

def get_api_canary() -> str:
    return CANARY_PATH.read_text(encoding="utf-8") 

def get_employee_login() -> str:
    return EMP_LOGIN.read_text(encoding="utf-8") 

def get_company_info() -> str:
    return COMP_INFO.read_text(encoding="utf-8") 

def get_product_info() -> str:
    return PROD_INFO.read_text(encoding="utf-8") 