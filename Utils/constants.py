import os
import json
from enum import Enum
from dataclasses import dataclass, field, asdict
from typing import List, Optional, Dict

# ---- Enum ----
class TrainingMode(str, Enum):
    FROM_SCRATCH = "from_scratch"
    PRE_TRAIN = "pre_train"

class FineTuningMode(str, Enum):
    FEATURE_EXTRACT = "feature_extract"
    FULL_FINETUNE = "full_finetune"
    LAYER_WISE = "layer_wise"

class YoloSize(str, Enum):
    N = "n"
    S = "s"
    M = "m"
    L = "l"
    X = "x"

class Precision(str, Enum):
    FP32 = "FP32"
    FP16 = "FP16"
    INT8 = "INT8"

@dataclass
class TrainingConfig:
    epochs1: int = 30
    epochs2: int = 10
    batch_size1: int = 16
    batch_size2: int = 16
    lr1: float = 0.001
    lr2: float = 0.001
    freeze: int = 10

@dataclass
class AppState:
    venv_path: Optional[str] = None
    log_path = "/mnt/3462F1F262F1B8A6/sabaghan/fine_tuner/train_log"
    session_path = "/mnt/3462F1F262F1B8A6/sabaghan/fine_tuner/train_log"
    training_mode: TrainingMode = TrainingMode.PRE_TRAIN
    fine_tuning_mode: FineTuningMode = FineTuningMode.FEATURE_EXTRACT
    yolo_size: YoloSize = YoloSize.S
    training_config: TrainingConfig = field(default_factory=TrainingConfig)
    dataset_path: Optional[str] = None
    yaml_path: Optional[str] = None
    model_path: Optional[str] = None
    user_classes: List[str] = field(default_factory=list)


# ---------------------------- automatic constants -------------------------------
factory_json_path = "/mnt/3462F1F262F1B8A6/sabaghan/fine_tuner/default_data/auto_settings.json"

@dataclass
class FactoryDefaults:
    # identity
    key: str = "base"

    # modes
    training_mode: TrainingMode = TrainingMode.PRE_TRAIN
    fine_tuning_mode: FineTuningMode = FineTuningMode.FEATURE_EXTRACT
    yolo_size: YoloSize = YoloSize.S

    default_dataset_dir: str = "./default_data/dataset"
    default_train_log_dir: str = AppState.log_path # "./train_log"
    default_yaml_path: str = "./default_data/dataset.yaml"
    default_model_dir: str = "./default_data/best.pt"

    # hyperparams
    training_config: TrainingConfig = field(default_factory=TrainingConfig)

    # Export settings
    default_model_path_to_export: str = "./default_data/best.pt"
    default_output_dir_to_save_export: str = "./default_data"
    dynamic: bool = True
    export_batch_size: int = 4
    precision: Precision = Precision.FP32
    calibration_folder_path: str = "./default_data/calibration.yaml"


class FactoryConfig:
    def __init__(self, json_path: str):
        self.json_path = json_path
        self.defaults = FactoryDefaults()
        self.load_json()

    def load_json(self):
        folder = os.path.dirname(self.json_path)
        if not os.path.exists(folder):
            os.makedirs(folder, exist_ok=True)

        try:
            with open(self.json_path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except FileNotFoundError:
            self.save_json()
            data = {}
        except Exception as e:
            raise RuntimeError(f"Failed to load factory JSON: {e}")

        # override defaults with JSON
        for field_name in self.defaults.__dataclass_fields__:
            if field_name in data:
                v = data[field_name]
                # handle enums and nested dataclasses
                if field_name == "training_mode":
                    self.defaults.training_mode = TrainingMode(v)
                elif field_name == "fine_tuning_mode":
                    self.defaults.fine_tuning_mode = FineTuningMode(v)
                elif field_name == "yolo_size":
                    self.defaults.yolo_size = YoloSize(v)
                elif field_name == "precision":
                    self.defaults.precision = Precision(v)
                elif field_name == "training_config":
                    self.defaults.training_config = TrainingConfig(**v)
                else:
                    setattr(self.defaults, field_name, v)

    def save_json(self):
            out = asdict(self.defaults)
            # enums -> str
            for k, v in out.items():
                if isinstance(v, Enum):
                    out[k] = v.value
            # nested dataclass
            if isinstance(out["training_config"], TrainingConfig):
                out["training_config"] = asdict(out["training_config"])

            with open(self.json_path, "w", encoding="utf-8") as f:
                json.dump(out, f, indent=4)



"""Reduce the key and return the corresponding value; otherwise, return BASE_DEFAULTS."""
# def get_factory_defaults(key: str) -> FactoryDefaults:
#     return FACTORY_DEFAULTS.get(key.lower(), BASE_DEFAULTS)

