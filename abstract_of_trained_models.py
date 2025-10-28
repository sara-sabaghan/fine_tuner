# trained_models_controller.py
import os
import csv
import sys
import json
import datetime
import subprocess
from typing import Optional
from pathlib import Path

from PySide6.QtCore import Qt, QAbstractTableModel, QModelIndex, QSortFilterProxyModel
from PySide6.QtWidgets import (
    QMenu,
    QMessageBox,
    QFileDialog,
    QHeaderView,
    QAbstractItemView
)

# ---------- Helpers ----------
def sizeof_fmt(num, suffix="B"):
    for unit in ["", "K", "M", "G", "T", "P"]:
        if abs(num) < 1024.0:
            return f"{num:3.1f} {unit}{suffix}"
        num /= 1024.0
    return f"{num:.1f} P{suffix}"

def format_datetime(ts):
    return datetime.datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")

def compute_epochs_from_config(cfg: dict) -> Optional[int]:
    try:
        training_mode = (cfg.get("training_mode") or "").lower()
        fine_mode = (cfg.get("fine_tuning_mode") or "").lower()
        tc = cfg.get("training_config") or {}

        epochs1 = tc.get("epochs1")
        if epochs1 is None:
            epochs1 = tc.get("epochs") or tc.get("epoch")  # fallback
        epochs2 = tc.get("epochs2") or 0
        try:
            epochs1 = int(epochs1)
        except Exception:
            epochs1 = None
        try:
            epochs2 = int(epochs2)
        except Exception:
            epochs2 = 0

        if epochs1 is None:
            return None

        if "from scratch" in training_mode:
            return epochs1
        if "pre_train" in training_mode:
            if fine_mode in ("feature_extract", "full_finetune"):
                return epochs1
            elif fine_mode == "layer_wise":
                return epochs1 + (epochs2 or 0)
            else:
                return epochs1
        # fallback
        return epochs1
    except Exception:
        return None

def read_metrics_from_results_csv(csv_path: str):
    if not os.path.exists(csv_path):
        return {"loss": "", "precision": "", "recall": ""}

    try:
        with open(csv_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = [r for r in reader if any((v is not None and str(v).strip() != "") for v in r.values())]
            if not rows:
                return {"loss": "", "precision": "", "recall": ""}

            last = rows[-1]
            get_val = lambda d, keys: next((d[k] for k in d if k.lower() in [kk.lower() for kk in keys] and str(d[k]).strip() != ""), "")

            box_loss = get_val(last, ["train/box_loss"])
            cls_loss = get_val(last, ["train/cls_loss"])
            dfl_loss = get_val(last, ["train/train/dfl_loss"])
            loss = box_loss + cls_loss + dfl_loss
            precision = get_val(last, ["precision", "Precision", "prec", "mAP", "map", "metrics/precision(B)"])
            recall = get_val(last, ["recall", "Recall", "rec", "metrics/recall(B)"])

            def sanitize(v):
                if v is None:
                    return ""
                s = str(v).strip()
                if "/" in s:
                    parts = [p.strip() for p in s.split("/")]
                    return parts[0] if parts else s
                return s

            return {"loss": sanitize(loss), "precision": sanitize(precision), "recall": sanitize(recall)}
    except Exception as e:
        print(f"[TrainedModels] Failed to read CSV {csv_path}: {e}")
        return {"loss": "", "precision": "", "recall": ""}

# ---------- Table model ----------
class TrainedModelsTableModel(QAbstractTableModel):
    HEADERS = [
        "Model Name",
        "Date Trained",
        "Size",
        "Epochs",
        "Loss",
        "Precision",
        "Recall",
    ]

    def __init__(self, parent=None):
        super().__init__(parent)
        self._rows = []

    def load_from_folder(self, sessions_root: str, results_csv_name: str = "results.csv"):
        """
        sessions_root: The path to the folder containing the session folders (named by date).
        For each session:
        - Read config_data.json
        - Calculate epochs
        - Read runs/results.csv and metrics
        - Find runs/weights/best.pt or last.pt and file size
        """
        rows = []
        if not os.path.exists(sessions_root):
            self.beginResetModel()
            self._rows = []
            self.endResetModel()
            return

        # List session folders (directory only)
        try:
            candidates = sorted(os.listdir(sessions_root))
        except Exception:
            candidates = []

        for entry in candidates:
            session_path = os.path.join(sessions_root, entry)
            if not os.path.isdir(session_path):
                continue

            # default values
            model_display_name = entry
            model_path = ""  # actual .pt path if found
            size = ""
            date_trained = ""
            epochs_val = ""
            loss = ""
            precision = ""
            recall = ""

            # 1) read config_data.json (inside session or another path which was session_path/config_data.json in the example)
            cfg_path = os.path.join(session_path, "config_data.json")
            cfg = {}
            if os.path.exists(cfg_path):
                try:
                    with open(cfg_path, "r", encoding="utf-8") as f:
                        cfg = json.load(f)
                except Exception as e:
                    print(f"[TrainedModels] failed to parse {cfg_path}: {e}")

            # compute epochs
            try:
                computed = compute_epochs_from_config(cfg)
                if computed is not None:
                    epochs_val = str(computed)
            except Exception:
                epochs_val = ""

            # 2) find runs/results.csv inside session
            runs_dir = os.path.join(session_path, "runs")
            csv_path = os.path.join(runs_dir, results_csv_name)
            metrics = read_metrics_from_results_csv(csv_path)
            loss = metrics.get("loss", "")
            precision = metrics.get("precision", "")
            recall = metrics.get("recall", "")

            # 3) find weights (best.pt or last.pt)
            weights_dir = os.path.join(runs_dir, "weights")
            chosen_weight = None
            if os.path.exists(weights_dir) and os.path.isdir(weights_dir):
                # prefer best.pt then last.pt then any *.pt
                cand_best = os.path.join(weights_dir, "best.pt")
                cand_last = os.path.join(weights_dir, "last.pt")
                if os.path.exists(cand_best):
                    chosen_weight = cand_best
                elif os.path.exists(cand_last):
                    chosen_weight = cand_last
                else:
                    # any pt file
                    pts = [os.path.join(weights_dir, f) for f in sorted(os.listdir(weights_dir)) if f.endswith(".pt")]
                    if pts:
                        chosen_weight = pts[-1]
            if chosen_weight:
                model_path = chosen_weight
                try:
                    st = os.stat(chosen_weight)
                    size = sizeof_fmt(st.st_size)
                    date_trained = format_datetime(st.st_mtime)
                    model_display_name = os.path.basename(chosen_weight)
                except Exception:
                    size = ""
                    date_trained = ""
            else:
                # اگر weight پیدا نشد، می‌تونیم از timestamp پوشه session استفاده کنیم
                try:
                    st = os.stat(session_path)
                    date_trained = format_datetime(st.st_mtime)
                except Exception:
                    pass

            rows.append({
                "model_name": model_display_name,
                "path": model_path or session_path,
                "date_trained": date_trained,
                "size": size,
                "epochs": epochs_val,
                "loss": loss,
                "precision": precision,
                "recall": recall,
            })

        # Load into model
        self.beginResetModel()
        self._rows = rows
        self.endResetModel()

    # Qt interface
    def rowCount(self, parent=QModelIndex()):
        return len(self._rows)

    def columnCount(self, parent=QModelIndex()):
        return len(self.HEADERS)

    def data(self, index, role=Qt.DisplayRole):
        if not index.isValid():
            return None
        row = self._rows[index.row()]
        col = index.column()
        if role == Qt.DisplayRole:
            if col == 0:
                return row["model_name"]
            elif col == 1:
                return row["date_trained"]
            elif col == 2:
                return row["size"]
            elif col == 3:
                return str(row["epochs"])
            elif col == 4:
                return str(row["loss"])
            elif col == 5:
                return str(row["precision"])
            elif col == 6:
                return str(row["recall"])
        if role == Qt.TextAlignmentRole:
            return Qt.AlignCenter
        return None

    def headerData(self, section, orientation, role=Qt.DisplayRole):
        if role != Qt.DisplayRole:
            return None
        if orientation == Qt.Horizontal:
            return self.HEADERS[section]
        else:
            return str(section + 1)

    def get_row(self, row_idx: int):
        if 0 <= row_idx < len(self._rows):
            return self._rows[row_idx]
        return None

# ---------- Controller (only needs QTableView) ----------
class TrainedModelsController:
    """
        controller = TrainedModelsController(self.ui.tbTrainedModels, sessions_root)
        controller.refresh()
        controller.set_filter("2025-10")
    """
    def __init__(self, table_view, sessions_root: str):
        self.table_view = table_view

        self.table_view.setColumnWidth(0, 200)
        self.table_view.setColumnWidth(1, 200)
        self.table_view.setColumnWidth(2, 50)
        self.table_view.setColumnWidth(3, 50)
        self.table_view.setColumnWidth(4, 50)

        self.sessions_root = sessions_root

        self.model = TrainedModelsTableModel(self.table_view)
        self.proxy = QSortFilterProxyModel(self.table_view)
        self.proxy.setSourceModel(self.model)
        self.proxy.setFilterCaseSensitivity(Qt.CaseInsensitive)
        self.proxy.setFilterKeyColumn(0)

        self.table_view.setModel(self.proxy)
        self.table_view.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table_view.setSelectionMode(QAbstractItemView.SingleSelection)
        self.table_view.setSortingEnabled(True)
        self.table_view.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table_view.verticalHeader().setVisible(False)

        # Context menu and events
        self.table_view.setContextMenuPolicy(Qt.CustomContextMenu)
        self.table_view.customContextMenuRequested.connect(self.open_context_menu)
        self.table_view.doubleClicked.connect(self.on_double_click)

    def refresh(self):
        self.model.load_from_folder(self.sessions_root)
        try:
            self.table_view.sortByColumn(1, Qt.DescendingOrder)
        except Exception:
            pass

    def set_filter(self, text: str):
        self.proxy.setFilterFixedString(text)

    # Context menu
    def open_context_menu(self, pos):
        idx = self.table_view.indexAt(pos)
        if not idx.isValid():
            return
        src_idx = self.proxy.mapToSource(idx)
        row = src_idx.row()
        data = self.model.get_row(row)
        if data is None:
            return

        menu = QMenu()
        act_delete = menu.addAction("Delete model file")
        act_view_log = menu.addAction("View logs")
        act_reveal = menu.addAction("Reveal in folder")

        action = menu.exec(self.table_view.viewport().mapToGlobal(pos))
        if action == act_delete:
            self.action_delete_model(data)
        elif action == act_view_log:
            self.action_view_runs_folder(data)
        elif action == act_reveal:
            self.action_reveal_in_folder(data)

    def on_double_click(self, index):
        src_idx = self.proxy.mapToSource(index)
        row = src_idx.row()
        data = self.model.get_row(row)
        if not data:
            return

        info = (
            f"Model Name: {data.get('model_name','')}\n"
            f"Path: {data.get('path','')}\n"
            f"Date Trained: {data.get('date_trained','')}\n"
            f"Size: {data.get('size','')}\n"
            f"Epochs: {data.get('epochs','')}\n"
            f"Loss: {data.get('loss','')}\n"
            f"Precision: {data.get('precision','')}\n"
            f"Recall: {data.get('recall','')}\n"
        )
        QMessageBox.information(self.table_view, "Model details", info)

    def action_delete_model(self, data):
        path = data["path"]
        if os.path.isfile(path):
            reply = QMessageBox.question(
                self.table_view,
                "Confirm delete",
                f"Are you sure you want to delete {os.path.basename(path)}?\nThis will remove the file from disk.",
                QMessageBox.Yes | QMessageBox.No,
            )
            if reply != QMessageBox.Yes:
                return
            try:
                os.remove(path)
                QMessageBox.information(self.table_view, "Deleted", f"{os.path.basename(path)} deleted.")
                self.refresh()
            except Exception as e:
                QMessageBox.warning(self.table_view, "Delete failed", str(e))
        else:
            QMessageBox.information(self.table_view, "Delete", "No weight file to delete (session folder).")

    def action_view_runs_folder(self, data):
        path = data.get("path", "")
        session_folder = path if os.path.isdir(path) else os.path.dirname(path)
        runs_dir = Path(session_folder).parent

        if not os.path.exists(runs_dir):
            QMessageBox.information(self.table_view, "Not Found", f"No 'runs' folder found in:\n{session_folder}")
            return

        try:
            if sys.platform.startswith("linux"):
                subprocess.Popen(["xdg-open", runs_dir])
            elif sys.platform.startswith("win"):
                os.startfile(runs_dir)
            elif sys.platform == "darwin":
                subprocess.Popen(["open", runs_dir])
            else:
                QMessageBox.information(self.table_view, "Unsupported", "Cannot open folder on this OS.")
        except Exception as e:
            print(session_folder)
            QMessageBox.warning(self.table_view, "Open Failed", f"Could not open folder:\n{e}")

    def action_reveal_in_folder(self, data):
        folder = data["path"] if os.path.isdir(data["path"]) else os.path.dirname(data["path"])
        if os.name == "nt":
            os.startfile(folder)
        else:
            import subprocess
            try:
                subprocess.Popen(["xdg-open", folder])
            except Exception:
                try:
                    subprocess.Popen(["open", folder])
                except Exception as e:
                    QMessageBox.warning(self.table_view, "Reveal failed", str(e))
