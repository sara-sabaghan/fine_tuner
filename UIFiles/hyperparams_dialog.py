from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout, QGroupBox,
    QSpinBox, QDoubleSpinBox, QPushButton, QWidget, QLabel
)
from PySide6.QtCore import Qt
from PySide6.QtCore import QLocale

QLocale.setDefault(QLocale(QLocale.English, QLocale.UnitedStates))

class HyperparamsDialog(QDialog):
    def __init__(self, training_mode: str, fine_tuning_mode: str, defaults: dict, parent: QWidget | None = None):
        super().__init__(parent)
        self.setWindowTitle("Adjust Hyperparameters")
        self.setModal(True)
        self.setMinimumWidth(480)

        self.tmode = (training_mode or "").lower()
        self.fmode = (fine_tuning_mode or "").lower()
        self.d = defaults or {}

        # ------- Root layout + style -------
        root = QVBoxLayout(self)
        root.setContentsMargins(12, 12, 12, 12)
        root.setSpacing(10)

        title = QLabel("  Training Settings")
        title.setStyleSheet("color:#E6EAF2;font-size:16px;font-weight:600;")
        root.addWidget(title)

        self.form_widgets = {}

        # Build sections according to modes
        if self.tmode == "from_scratch":
            # One stage, no freeze
            box1 = self._stage_box(
                title="Stage 1 (from scratch)",
                include_freeze=False,
                epochs_key="epochs1",
                batch_key="batch1",
                lr_key="lr1"
            )
            root.addWidget(box1)

        elif self.tmode == "pre_train":
            if self.fmode == "feature_extract":
                # One stage with freeze
                box1 = self._stage_box(
                    title="Stage 1 (Feature Extraction)",
                    include_freeze=True,
                    epochs_key="epochs1",
                    batch_key="batch1",
                    lr_key="lr1",
                    freeze_key="freeze"
                )
                root.addWidget(box1)

            elif self.fmode == "full_finetune":
                # One stage, freeze = 0 (disabled)
                box1 = self._stage_box(
                    title="Stage 1 (Full Fine-tune)",
                    include_freeze=True,
                    epochs_key="epochs1",
                    batch_key="batch1",
                    lr_key="lr1",
                    freeze_key="freeze",
                    freeze_locked_zero=True
                )
                root.addWidget(box1)

            elif self.fmode in ("layer_wise", "layerwise", "incremental", "continual"):
                # Two stages: stage1 with freeze, stage2 without freeze
                box1 = self._stage_box(
                    title="Stage 1 (Frozen)",
                    include_freeze=True,
                    epochs_key="epochs1",
                    batch_key="batch1",
                    lr_key="lr1",
                    freeze_key="freeze"
                )
                box2 = self._stage_box(
                    title="Stage 2 (Unfrozen)",
                    include_freeze=False,
                    epochs_key="epochs2",
                    batch_key="batch2",
                    lr_key="lr2"
                )
                root.addWidget(box1)
                root.addWidget(box2)
            else:
                # Fallback: one simple stage
                box1 = self._stage_box(
                    title="Stage 1",
                    include_freeze=False,
                    epochs_key="epochs1",
                    batch_key="batch1",
                    lr_key="lr1"
                )
                root.addWidget(box1)

        else:
            # Unknown training_mode => simple
            box1 = self._stage_box(
                title="Stage 1",
                include_freeze=False,
                epochs_key="epochs1",
                batch_key="batch1",
                lr_key="lr1"
            )
            root.addWidget(box1)

        # Buttons
        btns = QHBoxLayout()
        btns.addStretch(1)
        self.btn_cancel = QPushButton("Cancel")
        self.btn_ok = QPushButton("Apply")
        self.btn_ok.setDefault(True)
        btns.addWidget(self.btn_cancel)
        btns.addWidget(self.btn_ok)
        root.addLayout(btns)

        self.btn_cancel.clicked.connect(self.reject)
        self.btn_ok.clicked.connect(self.accept)

        self.setStyleSheet("""
            QDialog { background-color: #2A2E3F; }
            QGroupBox {
                color: #E6EAF2;
                border: 1px solid #3A3F55;
                border-radius: 10px;
                margin-top: 10px;
                font-weight: 600;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px; right: 10px;
                padding: 0 4px;
                background: transparent;
            }
            QLabel { color: #CDD3E1; min-height: 28px}
            QSpinBox, QDoubleSpinBox {
                background: #32384D; color: #E6EAF2;
                border: 1px solid #3A3F55; border-radius: 6px;
                padding: 4px 6px; min-height: 28px;
            }
            QPushButton {
                background: #3E4561; color: #E6EAF2;
                border: 1px solid #5C6AAE; border-radius: 8px;
                padding: 6px 12px;
            }
            QPushButton:hover { background: #4A5170; }
            QPushButton:default { border: 1px solid #6F86FF; }
        """)

    # ----- helpers -----
    def _stage_box(self, title: str, include_freeze: bool,
                   epochs_key: str, batch_key: str, lr_key: str,
                   freeze_key: str | None = None, freeze_locked_zero: bool = False) -> QGroupBox:
        box = QGroupBox(title)
        lay = QFormLayout(box)
        lay.setLabelAlignment(Qt.AlignRight)
        lay.setFormAlignment(Qt.AlignRight)

        # epochs
        sb_epochs = QSpinBox()
        sb_epochs.setRange(1, 10000)
        sb_epochs.setValue(int(self.d.get(epochs_key, 30)))
        self.form_widgets[epochs_key] = sb_epochs
        lay.addRow("Epochs", sb_epochs)

        # batch
        sb_batch = QSpinBox()
        sb_batch.setRange(1, 4096)
        sb_batch.setValue(int(self.d.get(batch_key, 16)))
        self.form_widgets[batch_key] = sb_batch
        lay.addRow("Batch size", sb_batch)

        # lr
        ds_lr = QDoubleSpinBox()
        ds_lr.setDecimals(6)
        ds_lr.setRange(1e-6, 1.0)
        ds_lr.setSingleStep(0.0005)
        ds_lr.setValue(float(self.d.get(lr_key, 0.001)))
        self.form_widgets[lr_key] = ds_lr
        lay.addRow("lr0", ds_lr)

        # freeze (optional)
        if include_freeze:
            sb_freeze = QSpinBox()
            sb_freeze.setRange(0, 30)
            if freeze_locked_zero:
                sb_freeze.setValue(0)
                sb_freeze.setEnabled(False)
            else:
                sb_freeze.setValue(int(self.d.get(freeze_key or "freeze", 10)))
            k = freeze_key or "freeze"
            self.form_widgets[k] = sb_freeze
            lay.addRow("Freeze (layers)", sb_freeze)

        return box

    def values(self) -> dict:
        """Return all edited values as a dict with known keys, missing ones are omitted."""
        out = {}
        for k, w in self.form_widgets.items():
            if isinstance(w, (QSpinBox, QDoubleSpinBox)):
                out[k] = float(w.value()) if isinstance(w, QDoubleSpinBox) else int(w.value())
        return out
