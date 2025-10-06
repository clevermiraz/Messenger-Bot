import gspread
from google.oauth2.service_account import Credentials
from tenacity import retry, stop_after_attempt, wait_exponential

from .config import settings

SCOPES = ["https://www.googleapis.com/auth/spreadsheets",
          "https://www.googleapis.com/auth/drive"]

creds = Credentials.from_service_account_file(
    settings.GOOGLE_SERVICE_ACCOUNT_FILE, scopes=SCOPES
)
gc = gspread.authorize(creds)
ss = gc.open_by_key(settings.SPREADSHEET_ID)
ORDERS_SHEET = ss.worksheet("Orders")
AUDIT_SHEET = ss.worksheet("Order_Status_Audit")
MSG_SHEET = ss.worksheet("Messages_Log")


@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=10))
def append_order_row(order_row: list):
    # order_row should align with Orders sheet columns
    return ORDERS_SHEET.append_row(order_row, value_input_option="USER_ENTERED")


def find_order_row_index(order_id: str):
    try:
        cell = ORDERS_SHEET.find(order_id)
        return cell.row
    except Exception:
        return None


def update_order_cell(row: int, col: int, value):
    ORDERS_SHEET.update_cell(row, col, value)
