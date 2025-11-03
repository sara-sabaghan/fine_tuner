# file: export_table_widget.py
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem,
    QMenu, QFileDialog, QMessageBox, QPushButton, QHeaderView,
    QDialog, QLabel, QDialogButtonBox
)
from PySide6.QtGui import QAction
from PySide6.QtCore import Qt, QThread, Signal, Slot
import json, os, datetime, sqlite3
import tensorrt as trt
import uuid
import time
import csv


# Optional DB clients:
try:
    import psycopg2
except Exception:
    psycopg2 = None
try:
    import pymysql
except Exception:
    pymysql = None

from Utils.logger import EXPORT_RECORDS_FILE
from Utils.logger import logger


class DbWorker(QThread):
    finished = Signal(bool, str)

    def __init__(self, db_config: dict, data: dict):
        super().__init__()
        self.db_config = db_config
        self.data = data
        self.key_value = data.get("row")
        self.table = db_config.get("table")
        self.schema = db_config.get("schema")

    def run(self):
        import mysql.connector

        try:
            conn = mysql.connector.connect(
                host=self.db_config["host"],
                user=self.db_config["user"],
                password=self.db_config["password"],
                database=self.schema,
            )
            cursor = conn.cursor()

            cursor.execute(f"SELECT COUNT(*) FROM {self.table} WHERE id = %s", (self.key_value,))
            count = cursor.fetchone()[0]

            if count == 0:
                self.finished.emit(False, f"No record found with id={self.key_value}")
                conn.close()
                return

            sql = f"""
                UPDATE {self.table}
                SET model_path = %s,
                    batch_size = %s,
                    half = %s,
                    int_8 = %s
                WHERE id = %s
            """
            cursor.execute(
                sql,
                (
                    self.data.get("model_path"),
                    self.data.get("batch_size"),
                    self.data.get("half"),
                    self.data.get("int_8"),
                    self.key_value
                )
            )

            conn.commit()
            conn.close()
            self.finished.emit(True, "Database updated successfully.")

        except Exception as e:
            self.finished.emit(False, f"Database update failed: {str(e)}")



class ExportTableWidget(QWidget):
    def __init__(self, table: QTableWidget, btn_reload:QPushButton, json_config_path: str = "./configs/db_config.json"):
        super().__init__()
        self.export_records_file = EXPORT_RECORDS_FILE
        self.json_config_path = json_config_path

        self.table = table
        self.table.setHorizontalHeaderLabels(["Model name", "Path", "Exported at", "Batch size", "half", "int8"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setContextMenuPolicy(Qt.CustomContextMenu)
        self.table.customContextMenuRequested.connect(self.on_context_menu)

        btn_reload.clicked.connect(self.populate_table)
        self.table.cellDoubleClicked.connect(self.on_row_double_clicked)

        self.populate_table()

    def on_row_double_clicked(self, row, column):
        record = {
            "model_name": self.table.item(row, 0).text() if self.table.item(row,0) else "",
            "export_path": self.table.item(row, 1).text() if self.table.item(row,1) else "",
            "export_date_iso": self.table.item(row, 2).text() if self.table.item(row,2) else "",
            "batch_size": self.table.item(row, 3).text() if self.table.item(row,3) else "",
            "half_flag": "1" if self.table.item(row, 4).text() == "Yes" else "0",
            "int8_flag": "1" if self.table.item(row, 5).text() == "Yes" else "0",
        }

        dlg = ExportRecordDetailDialog(record, self)
        dlg.exec()


    def populate_table(self):
        self.table.setRowCount(0)

        # --- read export records file ---
        valid_records = []
        updated_lines = []
        if os.path.exists(EXPORT_RECORDS_FILE):
            try:
                with open(EXPORT_RECORDS_FILE, newline='', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        path = (row.get("export_path") or "").strip()
                        if not path or not os.path.exists(path):
                            continue
                        valid_records.append(row)
                        updated_lines.append(row)
            except Exception as e:
                logger.exception(f"Failed to read export records file {EXPORT_RECORDS_FILE}: {e}")

        try:
            with open(EXPORT_RECORDS_FILE, "w", newline='', encoding='utf-8') as f:
                fieldnames = ["export_path","export_date_iso","batch_size","half_flag","int8_flag"]
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(updated_lines)
        except Exception as e:
            logger.exception(f"Failed to rewrite export records file {EXPORT_RECORDS_FILE}: {e}")

        for rec in valid_records:
            path = rec["export_path"]
            if not os.path.isfile(path):
                continue

            row = self.table.rowCount()
            self.table.insertRow(row)

            fname = os.path.basename(path)
            model_name = os.path.splitext(fname)[0]
            mtime = rec.get("export_date_iso", "")

            batch_size_str = rec.get("batch_size", "").strip()
            if batch_size_str == "-1":
                batch_size = "dynamic"
            else:
                batch_size = batch_size_str

            half_flag = "Yes" if rec.get("half_flag", "0") == "1" else "No"
            int8_flag = "Yes" if rec.get("int8_flag", "0") == "1" else "No"

            # set items
            self.table.setItem(row, 0, QTableWidgetItem(model_name))
            self.table.setItem(row, 1, QTableWidgetItem(path))
            self.table.setItem(row, 2, QTableWidgetItem(mtime))
            self.table.setItem(row, 3, QTableWidgetItem(batch_size))
            self.table.setItem(row, 4, QTableWidgetItem(half_flag))
            self.table.setItem(row, 5, QTableWidgetItem(int8_flag))

    @Slot()
    def on_context_menu(self, pos):
        item = self.table.itemAt(pos)
        if item is None:
            return
        row = item.row()
        menu = QMenu(self)
        action_save = QAction("Save engine path to DB", self)
        action_open = QAction("Open folder", self)
        action_save.triggered.connect(lambda: self.save_engine_path_to_db(row))
        action_open.triggered.connect(lambda: self.open_folder_for_row(row))
        menu.addAction(action_save)
        menu.addAction(action_open)
        menu.exec(self.table.mapToGlobal(pos))

    def open_folder_for_row(self, row):
        path_item = self.table.item(row, 1)
        if not path_item: return
        folder = os.path.dirname(path_item.text())
        # use native file dialog to open folder
        QFileDialog.getOpenFileName(self, "Open file", folder)

    def read_json_config(self):
        if not os.path.isfile(self.json_config_path):
            raise FileNotFoundError(f"JSON config not found: {self.json_config_path}")
        with open(self.json_config_path, "r", encoding="utf-8") as f:
            cfg = json.load(f)
        # Minimal validation
        required = ["table", "row"]
        for r in required:
            if r not in cfg:
                raise KeyError(f"Missing '{r}' in DB config JSON")
        return cfg

    def save_engine_path_to_db(self, row):
        # --- get values from table first ---
        path = self.table.item(row, 1).text()
        model_name = self.table.item(row, 0).text()
        batch_text = self.table.item(row, 3).text()
        batch = -1 if batch_text == "dynamic" else int(batch_text)
        half = True if self.table.item(row, 4).text() == "Yes" else False
        int8 = True if self.table.item(row, 5).text() == "Yes" else False

        # --- create confirmation message ---
        msg = (
            f"Do you want to save this export record to the database?\n\n"
            f"Model: {model_name}\n"
            f"Path: {path}\n"
            f"Batch size: {batch_text}\n"
            f"Half: {half}\n"
            f"Int8: {int8}"
        )

        # --- ask user for confirmation ---
        reply = QMessageBox.question(
            self,
            "Confirm Save",
            msg,
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply != QMessageBox.Yes:
            # user cancelled
            return

        # --- read config ---
        try:
            cfg = self.read_json_config()
        except Exception as e:
            QMessageBox.critical(self, "Config Error", str(e))
            return

        # --- prepare data dict ---
        data = {
            "row": cfg["row"],
            "model_path": path,
            "batch_size": batch,
            "half": half,
            "int_8": int8
        }

        # --- launch worker ---
        self.worker = DbWorker(cfg, data)
        self.worker.finished.connect(self.on_db_finished)
        self.worker.start()




    def on_db_finished(self, success: bool, message: str):
        if success:
            QMessageBox.information(self, "Success", message)
        else:
            QMessageBox.critical(self, "DB Error", message)



class ExportRecordDetailDialog(QDialog):
    def __init__(self, record: dict, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Export Record Details")
        self.setMinimumWidth(400)

        layout = QVBoxLayout(self)

        # Add labels for each field
        layout.addWidget(QLabel(f"Model name: {record.get('model_name','')}"))
        layout.addWidget(QLabel(f"Export path: {record.get('export_path','')}"))
        layout.addWidget(QLabel(f"Exported at: {record.get('export_date_iso','')}"))
        layout.addWidget(QLabel(f"Batch size: {record.get('batch_size','')}"))
        layout.addWidget(QLabel(f"Half: {'Yes' if record.get('half_flag','0')=='1' else 'No'}"))
        layout.addWidget(QLabel(f"Int8: {'Yes' if record.get('int8_flag','0')=='1' else 'No'}"))

        # OK button to close
        buttons = QDialogButtonBox(QDialogButtonBox.Ok)
        buttons.accepted.connect(self.accept)
        layout.addWidget(buttons)

