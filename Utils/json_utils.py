import json

from Utils.constants import AppState, TrainingMode, FineTuningMode, YoloSize

# ---- json_utils ----
class JsonUtils:
    def __init__(self, config_path="configs/config_data.json"):
        self.config_path = config_path
        self.state = AppState()
        self.read_config()

    def read_config(self):
        try:
            with open(self.config_path, 'r') as f:
                cfg = json.load(f)

            self.state.log_path = cfg.get("log_path", "/mnt/3462F1F262F1B8A6/sabaghan/fine_tuner/train_log")
            self.state.session_path = cfg.get("session_path", "/mnt/3462F1F262F1B8A6/sabaghan/fine_tuner/train_log")
            # Initializing Enums by converting string to Enum
            self.state.training_mode = TrainingMode(cfg.get("training_mode", "pre_train"))
            self.state.fine_tuning_mode = FineTuningMode(cfg.get("fine_tuning_mode", "feature_extract"))
            self.state.yolo_size = YoloSize(cfg.get("yolo_size", "n"))

            # TrainingConfig
            tr = cfg.get("training_config", {})
            self.state.training_config.epochs1 = tr.get("epochs1", 30)
            self.state.training_config.epochs2 = tr.get("epochs2", 10)
            self.state.training_config.batch_size1 = tr.get("batch_size1", 16)
            self.state.training_config.batch_size2 = tr.get("batch_size2", 16)
            self.state.training_config.lr1 = tr.get("lr1", 0.001)
            self.state.training_config.lr2 = tr.get("lr2", 0.001)
            self.state.training_config.freeze = tr.get("freeze", 10)

            self.state.venv_path = cfg.get("venv_path")
            self.state.yaml_path = cfg.get("yaml_path")
            self.state.dataset_path = cfg.get("dataset_path")
            self.state.model_path = cfg.get("model_path")
            self.state.user_classes = cfg.get("user_classes", [])

        except FileNotFoundError:
            pass

    def save_config(self):
        cfg = {
            "venv_path": self.state.venv_path,
            "log_path": self.state.log_path,
            "session_path": self.state.session_path,
            "training_mode": self.state.training_mode.value,
            "fine_tuning_mode": self.state.fine_tuning_mode.value,
            "yolo_size": self.state.yolo_size.value,
            "training_config": {
                "epochs1": self.state.training_config.epochs1,
                "epochs2": self.state.training_config.epochs2,
                "batch_size1": self.state.training_config.batch_size1,
                "batch_size2": self.state.training_config.batch_size2,
                "lr1": self.state.training_config.lr1,
                "lr2": self.state.training_config.lr2,
                "freeze": self.state.training_config.freeze
            },
            "dataset_path": self.state.dataset_path,
            "yaml_path": self.state.yaml_path,
            "model_path": self.state.model_path,
            "user_classes": self.state.user_classes
        }
        with open(self.config_path, 'w', encoding='utf-8') as f:
            json.dump(cfg, f, indent=4)
