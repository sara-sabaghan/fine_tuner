from PySide6.QtWidgets import QListWidget, QListWidgetItem, QHBoxLayout, QApplication, QMainWindow, QFileDialog, QInputDialog
from PySide6.QtCore import Qt, QProcess, QTimer
from PySide6.QtGui import QTextCharFormat, QColor, QFont, QFontMetrics, QTextCursor
from UIUtils.GUIBackend import GUIBackend
from PySide6 import QtCore
from pathlib import Path
from datetime import datetime
import copy
import yaml
import time
import platform
import subprocess
import os, shlex, shutil

from UIFiles.mainwindow import Ui_MainWindow
from train import show_cmd_preview, build_yolo_train_cmds
from Utils.json_utils import JsonUtils
from Utils.constants import TrainingMode, FineTuningMode, YoloSize, factory_json_path, FactoryConfig, Precision
from UIFiles.hyperparams_dialog import HyperparamsDialog
from export_engine import ExportThread
from trained_models_table import TrainedModelsController
from Utils.logger import logger, append_export_record
from export_engines_table import ExportTableWidget


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ds = False
        self.yml = False
        self.model = False
        show_cmd_preview(self.ds, self.yml, self.model, self.ui.teCommandPreview)

        # -------------------- Window Settings ----------------
        self.ui.close_btn.clicked.connect(self.close_win)
        self.ui.minimize_btn.clicked.connect(self.minimize)
        self.ui.maximize_btn.clicked.connect(self.maximize)
        GUIBackend.set_win_frameless(self)
        # ------------------- End Window Settings -------------

        # --------------------- Model -------------------------
        self.config = JsonUtils()

        self.config.read_config()
        self.config.state.user_classes = []
        self.config.state.dataset_path = ""
        self.config.state.yaml_path = ""
        self.config.state.model_path = None
        self.config.state.session_path = self.config.state.log_path
        self.config.save_config()

        if self.config.state.training_mode == TrainingMode.FROM_SCRATCH:
            self.ui.cbTrainFromScratch.setChecked(True)
            self.on_train_from_scratch_checkbox_clicked(2)
        else:
            self.ui.cbTrainFromScratch.setChecked(False)
            self.on_train_from_scratch_checkbox_clicked(0)

        self.ui.cbTrainFromScratch.stateChanged.connect(self.on_train_from_scratch_checkbox_clicked)
        self.ui.btnBrowsePretrained.clicked.connect(self.btnBrowsePretrained_clicked)

        self.ui.rbyolon.clicked.connect(lambda: self.rbyolo_clicked("n"))
        self.ui.rbyolos.clicked.connect(lambda: self.rbyolo_clicked("s"))
        self.ui.rbyolom.clicked.connect(lambda: self.rbyolo_clicked("m"))
        self.ui.rbyolol.clicked.connect(lambda: self.rbyolo_clicked("l"))
        self.ui.rbyolox.clicked.connect(lambda: self.rbyolo_clicked("x"))
        self.rbyolo_clicked("n")

        self.ui.rbFeatureExtraction.clicked.connect(lambda: self.rbFT_clicked("feature_extract"))
        self.ui.rbFullFT.clicked.connect(lambda: self.rbFT_clicked("full_finetune"))
        self.ui.rbLayerWise.clicked.connect(lambda: self.rbFT_clicked("layer_wise"))
        self.rbFT_clicked("feature_extract")
        # -------------------- End Model -----------------------

        # --------------------- Dataset -----------------------
        self.ui.btnBrowseDataset.clicked.connect(self.btnBrowseDataset_clicked)
        # --------------------- End Dataset -----------------------

        # ----------------------- Yaml -------------------------  
        self.yaml_data = None      
        self.ui.btnBrowseYaml.clicked.connect(self.btnBrowseYaml_clicked)
        self.ui.btnAddClass.clicked.connect(self.btnAddClass_clicked)
        self.ui.btnRemoveClass.clicked.connect(self.delete_selected_item)
        self.ui.btnGenerateYaml.clicked.connect(self.btnGenerateYaml_clicked)
        self.ui.generate_yml_lb.setTextInteractionFlags(Qt.TextSelectableByKeyboard | Qt.TextSelectableByMouse)
        self.ui.lwClasses.itemDoubleClicked.connect(self.rename_class_dialog)
        # --------------------- End Yaml -----------------------

        # --------------------- Train ----------------------
        self._auto_mode = False
        self.ui.btnAdjustHparams.clicked.connect(self.on_btnAdjustHparams_clicked)
        self.ui.btnStartTraining.clicked.connect(self.on_click_start_training)
        self.ui.btnStopTraining.clicked.connect(self.on_click_stop_training)
        self.ui.btnOpenLogFolder.clicked.connect(self.on_btnOpenLogFolder)
        # ----------------- End Train ----------------------

        # ----------------- Export -------------------------
        self.ui.btnBrowseModel.clicked.connect(self.on_btnBrowseModel_clicked)
        self.ui.btnBrowseOutput.clicked.connect(self.on_btnBrowseOutput_clicked)
        self.ui.groupInt8.setVisible(False)
        self.ui.comboPrecision.currentIndexChanged.connect(self.comboPrecision_index_changed)

        self.ui.StartExporting_btn.clicked.connect(self.on_StartExporting_btn)
        self.ui.StopExporting_btn.clicked.connect(self.on_StopExporting_btn)

        self.ui.btnBrowseCalib.clicked.connect(self.btnBrowseCalibration_clicked)

        self.export_widget = ExportTableWidget(self.ui.tbEngineModels, self.ui.btnRefreshEngine)

        # ----------------- End Export ---------------------

        # ------------------ trained models --------------------
        self.export_thread = None
        sessions_root = self.config.state.log_path
        self.trained_models_ctrl = TrainedModelsController(self.ui.tbTrainedModels, sessions_root)
        self.trained_models_ctrl.refresh()
        self.ui.tabPanel.currentChanged.connect(self.update_models_table)

        self.ui.tbTrainedModels.setWordWrap(True)
        self.ui.tbTrainedModels.horizontalHeader().setStretchLastSection(True)

        # -------------- End trained models --------------------

        # ---------------------- Auto running ------------------------------
        self.ui.btnRunAuto.clicked.connect(self.Auto_running)
        self.ui.btnStopAuto.clicked.connect(self.Stop_auto)
        # ------------------ End Auto running ------------------------------


# ------------------------ functions -------------------------------
# ---------------------- Auto running ------------------------------
    def Stop_auto(self):
        self.ui.autoRunninglb.setText("")

        self.ui.comboPrecision.setEnabled(True)
        self.ui.labelPrecision.setEnabled(True)
        self.ui.groupInt8.setEnabled(True)
        self.ui.groupBox.setEnabled(True)
        self.ui.groupPaths.setEnabled(True)

        self._auto_mode = False
        self.on_click_stop_training()

    def Auto_running(self):
        self.ui.autoRunninglb.setText("Auto Running is in progress!")
        current_file = os.path.abspath(__file__)
        current_dir = os.path.dirname(current_file)
        print("Current directory:", current_dir)

        self._auto_mode = True
        factory_cfg = FactoryConfig(current_dir + factory_json_path)
        cfg = factory_cfg.defaults

        self._switch_tab_if_running(0)

        # hyperparameter tuning
        if not self._auto_mode:
                return
        print(cfg.training_config)
        self.config.read_config()
        self.config.state.training_config = copy.deepcopy(cfg.training_config)
        self.config.save_config()

        # model settings
        if not self._auto_mode:
                return
        if cfg.training_mode == TrainingMode.PRE_TRAIN:
            self.ui.cbTrainFromScratch.setChecked(False)
            self.btnBrowsePretrained_clicked(current_dir + cfg.default_model_dir[1:])
            if cfg.fine_tuning_mode == FineTuningMode.FEATURE_EXTRACT:
                self.ui.rbFeatureExtraction.setChecked(True)
            elif cfg.fine_tuning_mode == FineTuningMode.FULL_FINETUNE:
                self.ui.rbFullFT.setChecked(True)
            elif cfg.fine_tuning_mode == FineTuningMode.LAYER_WISE:
                self.ui.rbLayerWise.setChecked(True)

        else:
            self.ui.cbTrainFromScratch.setChecked(True)
            radio_mapping = {
                "n": self.ui.rbyolon,
                "s": self.ui.rbyolos,
                "m": self.ui.rbyolom,
                "l": self.ui.rbyolol,
                "x": self.ui.rbyolox
            }
            if cfg.yolo_size.value in radio_mapping:
                radio_mapping[cfg.yolo_size.value].setChecked(True)

        # dataset settings
        if not self._auto_mode:
                return
        dataset_dir = current_dir + cfg.default_dataset_dir[1:]
        self.btnBrowseDataset_clicked(dataset_dir)

        # yaml settings
        if not self._auto_mode:
                return
        yaml_path = current_dir + cfg.default_yaml_path[1:]
        self.btnBrowseYaml_clicked(yaml_path)
        self.ui.btnGenerateYaml.click()

        # export setting
        if not self._auto_mode:
                return
        if cfg.dynamic:
            self.ui.checkBoxAuto.setChecked(True)
        else:
            self.ui.checkBoxAuto.setChecked(False)

        self.ui.batch_size_sb.setValue(cfg.export_batch_size)

        if cfg.precision == Precision.FP16:
            self.ui.comboPrecision.setCurrentIndex(1)
        elif cfg.precision == Precision.INT8:
            self.ui.comboPrecision.setCurrentIndex(2)
        else:
            self.ui.comboPrecision.setCurrentIndex(0)

        self.ui.lineCalibFolder.setText(cfg.calibration_folder_path)

        # disable components
        self.ui.comboPrecision.setEnabled(False)
        self.ui.labelPrecision.setEnabled(False)
        self.ui.groupInt8.setEnabled(False)
        self.ui.groupBox.setEnabled(False)
        self.ui.groupPaths.setEnabled(False)

        # training
        if not self._auto_mode:
                return
        self.on_click_start_training()

        timers = [
            (2000, 1),
            (4000, 2),
            (6000, 3),
            (8000, 4),
        ]

        for delay, index in timers:
            QTimer.singleShot(delay, lambda idx=index: self._switch_tab_if_running(idx))

    def _switch_tab_if_running(self, index):
        if self._auto_mode:
            self.ui.tabPanel.setCurrentIndex(index)

# ------------------ End Auto running ------------------------------


# ------------------ trained models --------------------
    def update_models_table(self, tab_index):
        if tab_index == 5:
            sessions_root = self.config.state.log_path
            self.trained_models_ctrl = TrainedModelsController(self.ui.tbTrainedModels, sessions_root)
            self.trained_models_ctrl.refresh()

# -------------- End trained models --------------------

# ----------------- Export -------------------------
    def btnBrowseCalibration_clicked(self, file_path=None):
        if not file_path:
            file_path, _ = QFileDialog.getOpenFileName(
                self,
                "Select calibration YAML file",
                "",
                "YAML Files (*.yaml *.yml);;All Files (*)"
            )
        if file_path:
            self.ui.lineCalibFolder.setText(file_path)
        else:
            self.ui.lineCalibFolder.setText("No file selected")

    def comboPrecision_index_changed(self, index):
        if index == 2:
            self.ui.groupInt8.setVisible(True)
            self.ui.groupInt8.setEnabled(True)
            self.ui.btnBrowseCalib.setEnabled(True)
        else:
            self.ui.groupInt8.setVisible(False)


    def on_btnBrowseModel_clicked(self, file_path=None):
        text = self.ui.lineModelPath.text().strip()
        default_to_open = text if text and text != "No file selected" else ""
        if not file_path:
            file_path, _ = QFileDialog.getOpenFileName(
                self,
                "Select YOLO model (.pt) file",
                default_to_open,
                "PyTorch Model Files (*.pt)"
            )
        if file_path:
            self.ui.lineModelPath.setText(file_path)
        else:
            self.ui.lineModelPath.setText("No file selected")

    def on_btnBrowseOutput_clicked(self, save_dir=None):
        text = self.ui.lineOutputDir.text().strip()
        default_to_open = text if text and text != "No file selected" else ""
        if not save_dir:
            save_dir = QFileDialog.getExistingDirectory(
                self,
                "Select folder to save .engine file",
                default_to_open,
                QFileDialog.ShowDirsOnly | QFileDialog.DontResolveSymlinks
            )
        if save_dir:
            self.ui.lineOutputDir.setText(save_dir)
        else:
            self.ui.lineOutputDir.setText("No file selected")


    def on_StartExporting_btn(self):
        model_path = self.ui.lineModelPath.text()
        save_dir = self.ui.lineOutputDir.text()
        self.ui.comboPrecision.setEnabled(False)
        self.ui.labelPrecision.setEnabled(False)
        self.ui.groupInt8.setEnabled(False)
        self.ui.groupBox.setEnabled(False)
        self.ui.groupPaths.setEnabled(False)
        self.ui.StartExporting_btn.setEnabled(False)
        self.ui.btnStartTraining.setEnabled(False)
        self.ui.btnStopTraining.setEnabled(False)
        try:
            # log
            logger.info("----------------------- START EXPORTING -----------------------")
            self._append_term("Exporting model to engine format...\n")            
            self.export_thread = ExportThread(
                model_path=model_path,
                save_dir=save_dir,
                dynamic=self.ui.checkBoxAuto.isChecked(),
                batch_size=self.ui.batch_size_sb.value(),
                precision=self.ui.comboPrecision.currentText(),
                calib_data=self.ui.lineCalibFolder.text(),
            )
            self.export_thread.log_signal.connect(lambda txt: self._append_term(txt))
            self.export_thread.finished_signal.connect(self.on_export_finished)
            self.export_thread.start()
        except Exception as e:
            self.ui.comboPrecision.setEnabled(True)
            self.ui.labelPrecision.setEnabled(True)
            self.ui.groupInt8.setEnabled(True)
            self.ui.groupBox.setEnabled(True)
            self.ui.groupPaths.setEnabled(True)
            self.ui.StartExporting_btn.setEnabled(True)
            self.ui.btnStartTraining.setEnabled(True)
            self.ui.btnStopTraining.setEnabled(True)
            self._append_term(f"Export failed: {e}\n", error=True)

    # stop export
    def on_StopExporting_btn(self):
        self.ui.comboPrecision.setEnabled(True)
        self.ui.labelPrecision.setEnabled(True)
        self.ui.groupInt8.setEnabled(True)
        self.ui.groupBox.setEnabled(True)
        self.ui.groupPaths.setEnabled(True)
        self.ui.StartExporting_btn.setEnabled(True)
        self.ui.btnStartTraining.setEnabled(True)
        self.ui.btnStopTraining.setEnabled(True)
        if self.export_thread:
            self._append_term(f"Export stopped by user\n", error=True)
            self.export_thread.stop()

    # when export finished
    def on_export_finished(self, success, message):
        self.ui.comboPrecision.setEnabled(True)
        self.ui.labelPrecision.setEnabled(True)
        self.ui.groupInt8.setEnabled(True)
        self.ui.groupBox.setEnabled(True)
        self.ui.groupPaths.setEnabled(True)
        self.ui.StartExporting_btn.setEnabled(True)
        self.ui.btnStartTraining.setEnabled(True)
        self.ui.btnStopTraining.setEnabled(True)
        if success:
            self._append_term(f"Model exported successfully ✅\nPath: {message}\n")

            # path
            engine_name = os.path.basename(self.ui.lineModelPath.text()).replace(".pt", ".engine")
            export_path = os.path.join(self.ui.lineOutputDir.text(), engine_name)

            # batch size
            if self.ui.checkBoxAuto.isChecked():
                batch_size = -1
            else:
                batch_size = self.ui.batch_size_sb.value()

            # half & int8 flag
            if self.ui.comboPrecision.currentText() == 'FP16':
                half_flag = True
                int8_flag = False
            elif self.ui.comboPrecision.currentText() == 'INT8':
                int8_flag = True
                half_flag = False
            else:
                int8_flag = False
                half_flag = False

            append_export_record(export_path, batch_size, half_flag, int8_flag)
        else:
            self._append_term(f"Export failed / stopped: {message}\n", error=True)

        self.ui.autoRunninglb.setText("")
# ----------------- End Export ---------------------

# --------------------- Train ----------------------
    def on_btnOpenLogFolder(self):
        runs_folder = os.path.join(self.config.state.session_path, "runs/")
        if not os.path.isdir(runs_folder):
            self.ui.lbLog.setText(f"⚠️ Folder does not exist: {runs_folder}")
            return

        system_name = platform.system()
        try:
            if system_name == "Windows":
                os.startfile(runs_folder)
            elif system_name == "Darwin":  # macOS
                subprocess.run(["open", runs_folder])
            else:  # Linux and others
                subprocess.run(["xdg-open", runs_folder])
            self.ui.lbLog.setText(f"✅ Opened folder: {runs_folder}")
        except Exception as e:
            self.ui.lbLog.setText(f"❌ Failed to open folder: {e}")

    def on_btnAdjustHparams_clicked(self):
        self.config.read_config()
        defaults = {
            "epochs1": self.config.state.training_config.epochs1,
            "epochs2": self.config.state.training_config.epochs2,
            "batch1":  self.config.state.training_config.batch_size1,
            "batch2":  self.config.state.training_config.batch_size2,
            "lr1":     self.config.state.training_config.lr1,
            "lr2":     self.config.state.training_config.lr2,
            "freeze":  self.config.state.training_config.freeze,
        }

        dlg = HyperparamsDialog(
            training_mode=self.config.state.training_mode.value,
            fine_tuning_mode=self.config.state.fine_tuning_mode.value,
            defaults=defaults,
            parent=self
        )

        if dlg.exec():
            self.config.read_config()
            vals = dlg.values()
            if "epochs1" in vals: self.config.state.training_config.epochs1 = vals["epochs1"]
            if "epochs2" in vals: self.config.state.training_config.epochs2 = vals["epochs2"]
            if "batch1"  in vals: self.config.state.training_config.batch_size1 = vals["batch1"]
            if "batch2"  in vals: self.config.state.training_config.batch_size2 = vals["batch2"]
            if "lr1"     in vals: self.config.state.training_config.lr1 = vals["lr1"]
            if "lr2"     in vals: self.config.state.training_config.lr2 = vals["lr2"]
            if "freeze"  in vals: self.config.state.training_config.freeze = vals["freeze"]
            self.config.save_config()

        show_cmd_preview(self.ds, self.yml, self.model, self.ui.teCommandPreview)


    def on_click_start_training(self):
        """Slot for Start Training button."""
        # make folder and save yaml file
        # log
        logger.info("----------------------- START TRAINING -----------------------")
        logger.info(f"Training started with config: {self.config.state.training_mode.value}")

        self.ui.lb_start_traianing.clear()

        if not (self.ds and self.yml and self.model):
            self.ui.lb_start_traianing.setStyleSheet("color: red;")
            self.ui.lb_start_traianing.setText("Please upload all required files before training! ⚠")
            # log
            logger.warning("Start training clicked but required files missing (ds/yml/model).")
            return

        train_log_dir = Path(self.config.state.log_path)
        train_log_dir.mkdir(exist_ok=True)

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        run_dir = train_log_dir / timestamp
        run_dir.mkdir(exist_ok=True)

        yaml_file_path = run_dir / "dataset.yaml"
        with open(yaml_file_path, "w", encoding="utf-8") as f:
            yaml.safe_dump(self.yaml_data, f, sort_keys=False, allow_unicode=True)

        self.config.read_config()
        self.config.state.session_path = str(run_dir)
        self.config.state.yaml_path = str(yaml_file_path)
        self.config.save_config()
        print(f"YAML file generated at: {yaml_file_path}")

        # copy dataset to log folder       
        self.config.read_config()
        ds_old_path = self.config.state.dataset_path
        session_path = self.config.state.session_path

        ds_new_path = os.path.join(session_path, os.path.basename(ds_old_path))
        shutil.copytree(ds_old_path, ds_new_path, dirs_exist_ok=True)
        print(f"✅ Dataset copied successfully to: {ds_new_path}")

        # copy dataset to log folder
        json_old_path = "./configs/config_data.json"
        session_path = self.config.state.session_path

        json_new_path = os.path.join(session_path, os.path.basename(json_old_path))
        shutil.copy2(json_old_path, json_new_path)
        print(f"✅ Json file copied successfully to: {json_new_path}")

        cmds = build_yolo_train_cmds()
        if not cmds:
            self.ui.pteLogs._append_term("No train command generated.\n", error=True)
            # log
            logger.error("No train commands were generated by build_yolo_train_cmds().")
            return

        self.ui.pteLogs.clear()
        self.ui.StopExporting_btn.setEnabled(False)
        self.ui.StartExporting_btn.setEnabled(False)
        self.ui.btnStartTraining.setEnabled(False)
        self.ui.btnAdjustHparams.setEnabled(False)

        self._train_cmd_queue = cmds[:]              # list[str]
        self._train_proc = QProcess(self)
        self._train_proc.setProcessChannelMode(QProcess.MergedChannels)
        self._train_proc.setWorkingDirectory(session_path)
        self._train_proc.readyReadStandardOutput.connect(self._on_train_log)
        self._train_proc.finished.connect(self._on_train_finished)

        self._start_next_train_cmd()


    def _start_next_train_cmd(self):
        """Run next command in the queue or finish if empty."""
        if not hasattr(self, "_train_cmd_queue") or not self._train_cmd_queue:
            self._append_term("\n--- All training jobs finished ---\n")
            self.ui.StopExporting_btn.setEnabled(True)
            self.ui.StartExporting_btn.setEnabled(True)
            self.ui.btnStartTraining.setEnabled(True)
            self.ui.btnAdjustHparams.setEnabled(True)
            return

        cmd = self._train_cmd_queue.pop(0)
        # log
        logger.info(f"Starting train command: {cmd}")

        self._append_term(f"\n---------------- cmd ----------------\n{cmd}\n\n")

        parts = shlex.split(cmd)
        program, args = parts[0], parts[1:]
        self._train_proc.setProgram(program)
        self._train_proc.setArguments(args)

        self._train_proc.start()


    def _on_train_log(self):
        """Stream QProcess stdout to Training Terminal."""
        data = bytes(self._train_proc.readAllStandardOutput()).decode("utf-8", errors="ignore")
        self._append_term(data)


    def _on_train_finished(self, exit_code:int, exit_status):
        """When one command finishes, run next or finalize."""
        if exit_code == 0:
            # log
            logger.info("Training completed successfully.")

            self._append_term("\n--- Job finished successfully ---\n")

            weight_folder = os.path.join(self.config.state.session_path, "runs/weights/best.pt")
            export_folder_last = os.path.join(self.config.state.session_path, "exports")
            self.ui.lineModelPath.setText(weight_folder)
            self.ui.lineOutputDir.setText(export_folder_last)

            QTimer.singleShot(300, self._start_next_train_cmd)
        else:
            # log
            logger.error(f"Training failed: {exit_code}")

            self._append_term(f"\n*** Job failed (code {exit_code}) ***\n", error=True)
            self._train_cmd_queue.clear()
            self.ui.StopExporting_btn.setEnabled(True)
            self.ui.StartExporting_btn.setEnabled(True)
            self.ui.btnStartTraining.setEnabled(True)
            self.ui.btnAdjustHparams.setEnabled(True)
            self.ui.gbConsole.setEnabled(True)
        if self._auto_mode:
            self.ui.tabPanel.setCurrentIndex(5)
            self.on_StartExporting_btn()
            self._auto_mode = False


    def _append_term(self, text: str, error: bool=False):
        te = self.ui.pteLogs
        cursor = te.textCursor()
        cursor.movePosition(QTextCursor.End)
        
        fmt = QTextCharFormat()
        fmt.setForeground(QColor("red") if error else QColor("white"))
        
        cursor.setCharFormat(fmt)
        cursor.insertText(text)
        te.setTextCursor(cursor)
        te.ensureCursorVisible()


    def on_click_stop_training(self):
        """Graceful stop; if not responded, force kill."""
        p = getattr(self, "_train_proc", None)
        if p and p.state() == QProcess.Running:
            self._append_term("\nStopping training...\n")
            # log
            logger.warning("User requested stop for training process.")
            p.terminate()
            QTimer.singleShot(3000, p.kill)

# --------------------------------------------------


# --------------------- Yaml -----------------------
    def rename_class_dialog(self, item: QListWidgetItem):
        if not item:
            return

        old_name = item.data(Qt.UserRole) or ""
        dlg = QInputDialog(self)
        dlg.setWindowTitle("Rename class")
        dlg.setLabelText("Class name:")
        dlg.setTextValue(old_name)
        dlg.setStyleSheet("""
            QLineEdit { color: #FFA500; }
        """)
        if dlg.exec():
            new_name = dlg.textValue().strip()
            new_name = new_name.strip()

        if not new_name:
            QMessageBox.information(self, "Invalid name", "Class name cannot be empty.")
            return

        current_names = [self.ui.lwClasses.item(i).data(Qt.UserRole) for i in range(self.ui.lwClasses.count())]
        current_names = [n for n in current_names if n is not None]
        idx = self.ui.lwClasses.row(item)
        other_names = [n for i, n in enumerate(current_names) if i != idx]
        if new_name in other_names:
            QMessageBox.information(self, "Duplicate", f"Class '{new_name}' already exists!")
            return

        item.setData(Qt.UserRole, new_name)
        item.setText(f"{idx + 1}. {new_name}")

        try:
            self.config.read_config()
            class_names = self.config.state.user_classes or []
            if len(class_names) < self.ui.lwClasses.count():
                class_names = [self.ui.lwClasses.item(i).data(Qt.UserRole) for i in range(self.ui.lwClasses.count())]
            else:
                class_names[idx] = new_name
            self.config.state.user_classes = class_names
            self.config.save_config()
        except Exception as e:
            print("Failed to update config:", e)
            QMessageBox.warning(self, "Save failed", "Could not save class name to config.")


    def reindex_classes(self):
        for i in range(self.ui.lwClasses.count()):
            item = self.ui.lwClasses.item(i)
            name = item.data(Qt.UserRole) or ""
            item.setText(f"{i+1}. {name}")

    def get_max_class_from_labels(self, folder_path):
        max_class = -1
        for filename in os.listdir(folder_path):
            if filename.endswith(".txt"):
                file_path = os.path.join(folder_path, filename)
                with open(file_path, 'r') as f:
                    for line in f:
                        parts = line.strip().split()
                        if parts:
                            try:
                                class_num = int(parts[0])
                                if class_num > max_class:
                                    max_class = class_num
                            except ValueError:
                                pass
        return max_class

    def get_max_class_from_dataset(self):
        subsets = ["train", "val", "test"]
        max_classes = []

        for subset in subsets:
            labels_folder = os.path.join(self.config.state.dataset_path, "labels", subset)
            max_class = self.get_max_class_from_labels(labels_folder)
            max_classes.append(max_class)

        return max(max_classes)

    def btnBrowseYaml_clicked(self, file_path=None):
        if not file_path:
            file_path, _ = QFileDialog.getOpenFileName(self, "Select YOLO config YAML file", "", "YAML Files (*.yaml *.yml)")
        if file_path:
            self.config.read_config()
            self.config.state.yaml_path  = file_path
            self.config.save_config()
            self.ui.leYamlPath.setText(file_path)

            nc, class_names = self.parse_yolo_yaml(file_path)

            self.config.read_config()
            self.config.state.user_classes = class_names
            self.config.save_config()

            if not isinstance(nc, int):
                nc = 0
            self.ui.sbNc.setValue(nc)
            self.populate_class_list_clean(class_names)
        else:
            self.ui.leYamlPath.setText("No file selected")

    def parse_yolo_yaml(self, yaml_path: str):
        try:
            with open(yaml_path, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)

            names = data.get("names")

            if isinstance(names, dict):
                names = list(names.values())

            if isinstance(names, list):
                num_classes = len(names)
            else:
                num_classes = data.get("nc", None)

            return num_classes, names

        except Exception as e:
            print(f"Error reading YAML file: {e}")
            return None, None


    def populate_class_list_clean(self, names: list[str] | None):
        self.ui.lwClasses.clear()

        self.ui.lwClasses.setAlternatingRowColors(False)
        self.ui.lwClasses.setUniformItemSizes(True)
        self.ui.lwClasses.setWordWrap(False)
        self.ui.lwClasses.setSpacing(4)

        self.ui.lwClasses.setStyleSheet("""
            QListWidget {
                background: #2A2E3F;
                border: 1px solid #3A3F55;
                border-radius: 8px;
                color: #E6EAF2;
                outline: none;
                padding: 6px;
            }
            QListWidget::item {
                margin: 3px 2px;
                padding: 8px 12px;
                border-radius: 8px;
            }
            QListWidget::item:selected {
                background: #3E4561;
                border: 1px solid #6F86FF;
            }
            QScrollBar:vertical { background: #2A2E3F; width: 10px; margin: 6px 0; }
            QScrollBar::handle:vertical { background: #4A5170; border-radius: 5px; min-height: 24px; }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
        """)

        if not names:
            empty = QListWidgetItem("No class defined.")
            empty.setTextAlignment(Qt.AlignCenter)
            self.ui.lwClasses.addItem(empty)
            return

        font = QFont()
        font.setPointSize(11)
        fm = QFontMetrics(font)

        max_width = 0
        for i, raw in enumerate(names, start=1):
            name = (str(raw) if raw is not None else "").strip() or "<no name>"
            item_text = f"{i}. {name}"

            item = QListWidgetItem(item_text)
            item.setFont(font)
            item.setData(Qt.UserRole, name)
            self.ui.lwClasses.addItem(item)

            text_width = fm.horizontalAdvance(item_text)
            if text_width > max_width:
                max_width = text_width

        self.ui.lwClasses.setMinimumWidth(max_width + 40)


    def btnAddClass_clicked(self):
        font = QFont()
        font.setPointSize(11)
        fm = QFontMetrics(font)
        max_width = 0

        name = self.ui.leNewClass.text()
        self.ui.leNewClass.clear()
        if not name:
            return

        for idx in range(self.ui.lwClasses.count()):
            existing_item = self.ui.lwClasses.item(idx)
            existing_name = existing_item.data(Qt.UserRole)
            if existing_name == name:
                print(f"Class '{name}' already exists!")
                return

        i = self.ui.sbNc.value()+1
        self.ui.sbNc.setValue(i)
        item_text = f"{i}. {name}"

        item = QListWidgetItem(item_text)
        item.setFont(font)
        item.setData(Qt.UserRole, name)
        self.ui.lwClasses.addItem(item)

        text_width = fm.horizontalAdvance(item_text)
        if text_width > max_width:
            max_width = text_width

        self.ui.lwClasses.setMinimumWidth(max_width + 40)

        self.config.read_config()
        class_names = self.config.state.user_classes
        class_names.append(name)
        self.config.state.user_classes = class_names
        self.config.save_config()

    def delete_selected_item(self):
        selected_item = self.ui.lwClasses.currentItem()
        if not selected_item:
                return

        self.ui.sbNc.setValue(self.ui.sbNc.value()-1)
        self.ui.lwClasses.takeItem(self.ui.lwClasses.row(selected_item))

        for idx in range(self.ui.sbNc.value()):
                item = self.ui.lwClasses.item(idx)
                name = item.data(Qt.UserRole)
                item.setText(f"{idx + 1}. {name}")

        self.config.read_config()
        class_names = self.config.state.user_classes
        # print(selected_item.text()[3:])
        if selected_item.text()[3:] in class_names:
            class_names.remove(selected_item.text()[3:])
            self.config.state.user_classes = class_names
            self.config.save_config()

    def btnGenerateYaml_clicked(self):
        if self.ds:
            if self.ui.sbNc.value() >= self.get_max_class_from_dataset():
                self.yaml_data = {
                    "path": self.config.state.dataset_path,
                    "train": "images/train",
                    "val": "images/val",
                    "test": "images/test",
                    "names": self.config.state.user_classes}

                self.yml = True
                self.ui.generate_yml_lb.setStyleSheet("color: green;")
                self.ui.generate_yml_lb.setText("Yaml data generated successfully✔️")
                show_cmd_preview(self.ds, self.yml, self.model, self.ui.teCommandPreview)
            else:
                self.ui.generate_yml_lb.setStyleSheet("color: red;")
                self.ui.generate_yml_lb.setText("The number of classes you provided is smaller than the number of classes in the dataset!")
        else:
            self.ui.generate_yml_lb.setStyleSheet("color: red;")
            self.ui.generate_yml_lb.setText("No dataset uploaded yet!")

# ------------------------------------------------------



# --------------------- Dataset -----------------------
    def count_images_and_labels(self, parent_dir):
        image_dir = os.path.join(parent_dir, 'images')
        label_dir = os.path.join(parent_dir, 'labels')

        result = {}

        subsets = ['train', 'val', 'test']

        for subset in subsets:
            image_subset_dir = os.path.join(image_dir, subset)
            label_subset_dir = os.path.join(label_dir, subset)

            if os.path.exists(image_subset_dir) and os.path.exists(label_subset_dir):
                num_images = len([f for f in os.listdir(image_subset_dir) if f.endswith(('.jpg', '.png', '.jpeg'))])
                num_labels = len([f for f in os.listdir(label_subset_dir) if f.endswith('.txt')])

                result[subset] = {
                    'images': num_images,
                    'labels': num_labels
                }
            else:
                if os.path.exists(image_subset_dir):
                    num_images = len([f for f in os.listdir(image_subset_dir) if f.endswith(('.jpg', '.png', '.jpeg'))])
                    result[subset] = {
                        'images' : num_images,
                        'labels' : f" '{label_subset_dir}' not found."
                    }
                elif os.path.exists(label_subset_dir):
                    num_labels = len([f for f in os.listdir(label_subset_dir) if f.endswith(('.jpg', '.png', '.jpeg'))])
                    result[subset] = {
                        'images' : f" '{image_subset_dir}' not found.",
                        'labels' : num_labels
                    }
                else:
                    result[subset] = {
                        'images' : " '{subset}' not found.",
                        'labels' : " '{subset}' not found."
                    }
                    print(f"Warning: Subdirectory '{subset}' not found.")

        return result


    def display_stats_in_browser(self, parent_dir):
        counts = self.count_images_and_labels(parent_dir)

        html_content = "<html><body style='font-family: Arial, sans-serif;'>"
        html_content += "<h3 style='color: #4CAF50;'>Dataset Statistics</h3>"

        for subset, counts in counts.items():
            html_content += f"<h4 style='color: #2196F3;'>{subset.capitalize()} set:</h4>"
            html_content += f"<ul style='list-style-type: none; padding-left: 0;'>"
            html_content += f"<li><strong>Images:</strong> <span style='color: #FF5722;'>{counts['images']} </span></li>"
            html_content += f"<li><strong>Labels:</strong> <span style='color: #FF5722;'>{counts['labels']} </span></li>"
            html_content += "</ul>"

        html_content += "</body></html>"

        self.ui.tbDatasetStats.setHtml(html_content)


    def btnBrowseDataset_clicked(self, file_path=None):
        if not file_path:
            file_path = QFileDialog.getExistingDirectory(self, "Select parent_directory", "", QFileDialog.ShowDirsOnly | QFileDialog.DontResolveSymlinks)
        if file_path:
            self.config.read_config()
            self.config.state.dataset_path = file_path
            self.config.save_config()
            self.ui.leDatasetPath.setText(file_path)

            self.ds =True
            show_cmd_preview(self.ds, self.yml, self.model, self.ui.teCommandPreview)

            self.display_stats_in_browser(file_path)
        else:
            self.ui.leDatasetPath.setText("No file selected")

# -----------------------------------------------------------------

# --------------------- Model -------------------------
    def on_train_from_scratch_checkbox_clicked(self, state):
        if state == 2:
            self.model = True
            self.ui.lePretrainedPath.clear()
            show_cmd_preview(self.ds, self.yml, self.model, self.ui.teCommandPreview)

            self.ui.btnBrowsePretrained.setEnabled(False)
            self.ui.lePretrainedPath.setEnabled(False)
            self.ui.rbFeatureExtraction.setEnabled(False)
            self.ui.rbFullFT.setEnabled(False)
            self.ui.rbLayerWise.setEnabled(False)

            self.ui.rbyolon.setEnabled(True)
            self.ui.rbyolos.setEnabled(True)
            self.ui.rbyolom.setEnabled(True)
            self.ui.rbyolol.setEnabled(True)
            self.ui.rbyolox.setEnabled(True)

            self.config.read_config()
            self.config.state.training_mode = TrainingMode.FROM_SCRATCH
            self.config.save_config()
        if state == 0:
            self.model = False
            show_cmd_preview(self.ds, self.yml, self.model, self.ui.teCommandPreview)

            self.ui.btnBrowsePretrained.setEnabled(True)
            self.ui.lePretrainedPath.setEnabled(True)
            self.ui.rbFeatureExtraction.setEnabled(True)
            self.ui.rbFullFT.setEnabled(True)
            self.ui.rbLayerWise.setEnabled(True)

            self.ui.rbyolon.setEnabled(False)
            self.ui.rbyolos.setEnabled(False)
            self.ui.rbyolom.setEnabled(False)
            self.ui.rbyolol.setEnabled(False)
            self.ui.rbyolox.setEnabled(False)

            self.config.read_config()
            self.config.state.training_mode = TrainingMode.PRE_TRAIN
            self.config.save_config()
        show_cmd_preview(self.ds, self.yml, self.model, self.ui.teCommandPreview)

    def btnBrowsePretrained_clicked(self, file_path=None):
        if not file_path:
            file_path, _ = QFileDialog.getOpenFileName(self, "Select pre-trained model", "", "PyTorch Model (*.pt)")
        if file_path:
            self.config.read_config()
            self.config.state.model_path = file_path
            self.config.save_config()
            self.ui.lePretrainedPath.setText(file_path)
            self.model = True
            show_cmd_preview(self.ds, self.yml, self.model, self.ui.teCommandPreview)
        else:
            self.ui.lePretrainedPath.setText("No file selected")

    def rbyolo_clicked(self, size):
        self.config.read_config()
        self.config.state.yolo_size = YoloSize(size)
        self.config.save_config()
        show_cmd_preview(self.ds, self.yml, self.model, self.ui.teCommandPreview)

    def rbFT_clicked(self, mode):
        self.config.read_config()
        self.config.state.fine_tuning_mode = FineTuningMode(mode)
        self.config.save_config()
        show_cmd_preview(self.ds, self.yml, self.model, self.ui.teCommandPreview)
# -------------------- End Model -----------------------


# ----------------------- window settings -------------------------
    def maximize(self) -> None:
        """This is a function that maximize window to taskbar.
        """
        if self.isMaximized():
            self.showNormal()
            self.isMaximizedFlag = False
        else:
            self.showMaximized()
            self.isMaximizedFlag = True
        self.ui.topFrame.setGeometry(self.rect())

    def minimize(self) -> None:
            """This is a function that minimize window to taskbar.
            """
            self.showMinimized()

    def close_win(self) -> None:
        """This is a function that close window after user confirm.
        """
        self.close()
        # sys.exit()

    def mousePressEvent(self, event) -> None:
        """This is an event function that called when mouse pressed on main ui.
        """
        if event.button() == QtCore.Qt.LeftButton:
            self.offset = QtCore.QPoint(event.position().x(),event.position().y())
        else:
            super().mousePressEvent(event)

    def mouseMoveEvent(self, event) -> None:
        """This is an event function that called when mouse moved on main ui.
        """
        if not hasattr(self, 'offset'):
            self.offset = None
        # move main ui if mouse pressed and then moved on top frame.
        if self.offset is not None and event.buttons() == QtCore.Qt.LeftButton and event.y() < self.ui.topFrame.height():
                self.move_refresh_time = time.time()
                self.move(self.pos() + QtCore.QPoint(event.scenePosition().x(), event.scenePosition().y()) - self.offset)

        else:
            super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event) -> None:
        """This is an event function that called when mouse released on main ui.
        """
        self.offset = None
        super().mouseReleaseEvent(event)
# -----------------------------------------------------------------
