import os
from PyPDF2 import PdfReader
import pandas as pd
from openpyxl import load_workbook
from pptx import Presentation


def extract_text_from_pdf(file_path):
    """Извлечение текста из PDF файла"""
    text = ""
    try:
        reader = PdfReader(file_path)
        for page in reader.pages:
            text += page.extract_text() + "\n"
    except Exception as e:
        print(f"Ошибка при чтении PDF {file_path}: {e}")
    return text


def extract_text_from_xlsx(file_path):
    """Извлечение текста из Excel файла"""
    text = ""
    try:
        wb = load_workbook(file_path, data_only=True)
        for sheet_name in wb.sheetnames:
            sheet = wb[sheet_name]
            text += f"Лист: {sheet_name}\n"
            for row in sheet.iter_rows(values_only=True):
                row_text = " | ".join([str(cell) if cell is not None else "" for cell in row])
                text += row_text + "\n"
    except Exception as e:
        print(f"Ошибка при чтении Excel {file_path}: {e}")
    return text


def extract_text_from_pptx(file_path):
    """Извлечение текста из PowerPoint файла"""
    text = ""
    try:
        prs = Presentation(file_path)
        for i, slide in enumerate(prs.slides):
            text += f"Слайд {i + 1}:\n"
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    text += shape.text + "\n"
    except Exception as e:
        print(f"Ошибка при чтении PowerPoint {file_path}: {e}")
    return text


def extract_text(file_path):
    """Основная функция извлечения текста из файла"""
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return extract_text_from_pdf(file_path)
    elif ext in [".xlsx", ".xls"]:
        return extract_text_from_xlsx(file_path)
    elif ext == ".pptx":
        return extract_text_from_pptx(file_path)
    else:
        return ""