from PySide6.QtCore import QThread, Signal
import subprocess, shlex, os

class ExportThread(QThread):
    log_signal = Signal(str)
    finished_signal = Signal(bool, str)

    def __init__(self, model_path, save_dir, dynamic=True, batch_size=None,
                 precision='FP32', calib_data=None):
        super().__init__()
        self.model_path = model_path
        self.save_dir = save_dir
        self.dynamic = dynamic
        self.batch_size = batch_size
        self.precision = precision
        self.calib_data = calib_data
        self._stop_requested = False
        self.process = None

    def run(self):
        try:
            os.makedirs(self.save_dir, exist_ok=True)
            engine_name = os.path.basename(self.model_path).replace(".pt", "")

            # Build command
            cmd = f"yolo export model={shlex.quote(self.model_path)} format=engine project={shlex.quote(self.save_dir)}"
            cmd += " device=0"
            if self.precision == 'FP16':
                cmd += " half=True"
            elif self.precision == 'INT8':
                cmd += " int8=True"

            if self.dynamic:
                cmd += " dynamic=True"
            else:
                cmd += f" batch={int(self.batch_size)}"

            if self.precision == 'INT8' and self.calib_data:
                cmd += f" data={shlex.quote(self.calib_data)}"

            self.log_signal.emit(f"Running:\n{cmd}\n")

            # Run subprocess with live output
            self.process = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)

            for line in self.process.stdout:
                line = line.rstrip()
                if self._stop_requested:
                    self.process.kill()
                    self.log_signal.emit("Export stopped by user.\n")
                    self.finished_signal.emit(False, "Stopped")
                    return
                self.log_signal.emit(line + "\n")

            self.process.wait()
            if self.process.returncode != 0:
                self.finished_signal.emit(False, "Failed")
            else:
                engine_name = os.path.basename(self.model_path).replace(".pt", "") + ".engine"
                default_engine_path = os.path.join(os.path.dirname(self.model_path), engine_name)
                final_engine_path = os.path.join(self.save_dir, engine_name)
                if default_engine_path != final_engine_path:
                    if os.path.exists(default_engine_path):
                        os.replace(default_engine_path, final_engine_path)
                    self.finished_signal.emit(True, final_engine_path)

                engine_path = os.path.join(self.save_dir, engine_name + ".engine")
                # self.finished_signal.emit(True, engine_path)
        except Exception as e:
            self.finished_signal.emit(False, str(e))

    def stop(self):
        self._stop_requested = True
        if self.process:
            self.process.kill()
