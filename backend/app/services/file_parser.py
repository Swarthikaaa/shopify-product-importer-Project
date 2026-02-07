import pandas as pd
from fastapi import UploadFile


def read_import_file(file: UploadFile) -> pd.DataFrame:
    """
    Reads CSV or Excel file and returns a pandas DataFrame
    """
    filename = file.filename.lower()

    if filename.endswith(".csv"):
        df = pd.read_csv(file.file)
    elif filename.endswith(".xlsx") or filename.endswith(".xls"):
        df = pd.read_excel(file.file)
    else:
        raise ValueError("Unsupported file format. Please upload CSV or Excel.")

    return df
