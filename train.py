from PySide6.QtWidgets import QTextEdit
import os

from Utils.json_utils import JsonUtils

def build_yolo_train_cmds() -> list[str]:
    config = JsonUtils()
    proj = config.state.session_path
    data = config.state.yaml_path
    model = config.state.model_path

    epochs1 = config.state.training_config.epochs1
    epochs2 = config.state.training_config.epochs2
    batch1  = config.state.training_config.batch_size1
    batch2  = config.state.training_config.batch_size2
    lr1     = config.state.training_config.lr1
    lr2     = config.state.training_config.lr2
    freeze  = config.state.training_config.freeze

    tmode = config.state.training_mode.value
    size = config.state.yolo_size.value
    fmode = config.state.fine_tuning_mode.value
    cmds: list[str] = []

    if tmode == "pre_train":
        if fmode == "feature_extract":
            cmd = f"yolo train model={model} data={data} epochs={epochs1} batch={batch1} lr0={lr1} freeze={freeze} project={proj} name=runs"
            cmds.append(cmd)

        elif fmode == "full_finetune":
            cmd = f"yolo train model={model} data={data} epochs={epochs1} batch={batch1} lr0={lr1} freeze=0 project={proj} name=runs"
            cmds.append(cmd)

        elif fmode == "layer_wise":
            name1 = "layerwise_run"
            cmd1 = f"yolo train model={model} data={data} epochs={epochs1} batch={batch1} lr0={lr1} freeze={freeze} project={proj} name={name1}"
            cmds.append(cmd1)

            last_pt = os.path.join(proj, name1, "weights", "last.pt")
            cmd2 = f"yolo train model={last_pt} data={data} epochs={epochs2} batch={batch2} lr0={lr2} freeze=0 project={proj} name=runs"
            cmds.append(cmd2)

        else:
            raise ValueError(f"Unknown fine_tuning_mode: {model}")
    elif tmode == "from_scratch":
        valid = {"n","s","m","l","x"}
        if size not in valid:
            size = "n"
        arch_yaml = f"yolov8{size}.pt"
        # name = f"from_scratch_yolov8{size}"

        cmd = f"yolo train model={arch_yaml} data={data} epochs={epochs1} batch={batch1} lr0={lr1} project={proj} name=runs"

        cmds.append(cmd)

    return cmds



def show_cmd_preview(ds: bool, yml: bool, model:bool, text_edit: QTextEdit):
    if ds and yml and model:
        text_edit.setStyleSheet("color: green;")
        cmds = build_yolo_train_cmds()
        print(cmds)
        text_edit.clear()
        i = 1
        for cmd in cmds:
            text_edit.insertPlainText(f"------------------- cmd{i} -------------------" + "\n")
            text_edit.insertPlainText(cmd + "\n")
            i += 1
    elif not model:
        text_edit.setStyleSheet("color: red;")
        text_edit.setText("Please choose the model pretrain file.")
    elif not ds:
        text_edit.setStyleSheet("color: red;")
        text_edit.setText("Please upload the dataset file.")
    elif not yml:
        text_edit.setStyleSheet("color: red;")
        text_edit.setText("Please generate the YAML file.")
    else:
        text_edit.setStyleSheet("color: red;")
        text_edit.setText("Waiting for files to be uploaded...")







