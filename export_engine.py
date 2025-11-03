from PySide6.QtCore import QThread, Signal
import subprocess, shlex, os
from datetime import datetime

from Utils.logger import logger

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

        logger.debug(f"Parameters: model_path={self.model_path}, save_dir={self.save_dir}, "
                     f"dynamic={self.dynamic}, batch_size={self.batch_size}, "
                     f"precision={self.precision}, calib_data={self.calib_data}")

    def run(self):
        logger.info("ExportThread started")

        try:
            # ensure save dir
            os.makedirs(self.save_dir, exist_ok=True)
            logger.debug(f"Ensured save_dir exists: {self.save_dir}")

            engine_name = os.path.basename(self.model_path).replace(".pt", "")

            # Build command
            cmd_parts = [
                "yolo",
                "export",
                f"model={shlex.quote(self.model_path)}",
                "format=engine",
                f"project={shlex.quote(self.save_dir)}",
                "device=0"
            ]

            if self.precision == 'FP16':
                cmd_parts.append("half=True")
            elif self.precision == 'INT8':
                cmd_parts.append("int8=True")
                if not self.calib_data:
                    logger.warning("INT8 precision requested but no calib_data provided")

            if self.dynamic:
                cmd_parts.append("dynamic=True")
            else:
                try:
                    # validate batch_size
                    b = int(self.batch_size)
                    if b <= 0:
                        raise ValueError("batch_size must be positive")
                    cmd_parts.append(f"batch={b}")
                except Exception as e:
                    logger.error(f"Invalid batch_size: {self.batch_size} -> {e}")
                    # still proceed but record warning
                    self.log_signal.emit(f"Warning: invalid batch_size '{self.batch_size}'. Using dynamic mode.\n")
                    cmd_parts.append("dynamic=True")

            if self.precision == 'INT8' and self.calib_data:
                cmd_parts.append(f"data={shlex.quote(self.calib_data)}")

            cmd = " ".join(cmd_parts)
            # send to UI
            self.log_signal.emit(f"Running:\n{cmd}\n")
            logger.info(f"Running export command: {cmd}")

            # Run subprocess with live output
            # prefer shell=False but existing code uses shell=True; keep as-is but be cautious
            self.process = subprocess.Popen(cmd, shell=True,
                                            stdout=subprocess.PIPE,
                                            stderr=subprocess.STDOUT,
                                            text=True, bufsize=1)

            # collect last lines in case of error
            last_lines = []

            for line in self.process.stdout:
                line = line.rstrip()
                # keep a rolling buffer of last 200 chars/lines for diagnostics
                last_lines.append(line)
                if len(last_lines) > 200:
                    last_lines.pop(0)

                if self._stop_requested:
                    # logger.warning("Stop requested by user; terminating subprocess")
                    try:
                        self.process.kill()
                        logger.info("Subprocess killed")
                    except Exception as kill_e:
                        logger.exception(f"Failed to kill subprocess: {kill_e}")
                    self.log_signal.emit("Export stopped by user.\n")
                    self.finished_signal.emit(False, "Stopped")
                    return

                # forward to UI
                self.log_signal.emit(line + "\n")
                # also log to file (use DEBUG to avoid noisy logs if desired)
                logger.debug(f"export stdout: {line}")

            self.process.wait()
            returncode = self.process.returncode
            logger.info(f"Subprocess finished with returncode={returncode}")

            if returncode != 0:
                # include some context from last_lines
                diagnostic = "\n".join(last_lines[-20:])
                logger.error(f"Export failed (returncode {returncode}). Last output:\n{diagnostic}")
                self.log_signal.emit("Export failed. See logs for details.\n")
                self.finished_signal.emit(False, "Failed")
                return
            else:
                # determine engine file path
                engine_name = os.path.basename(self.model_path).replace(".pt", "") + ".engine"
                default_engine_path = os.path.join(os.path.dirname(self.model_path), engine_name)
                final_engine_path = os.path.join(self.save_dir, engine_name)

                try:
                    if default_engine_path != final_engine_path:
                        if os.path.exists(default_engine_path):
                            os.replace(default_engine_path, final_engine_path)
                        else:
                            # maybe export already wrote to project dir (save_dir) or elsewhere
                            logger.debug(f"Default engine path not found: {default_engine_path}; "
                                         f"checking save_dir for {engine_name}")
                            # if file already exists in save_dir, that's fine
                            if not os.path.exists(final_engine_path):
                                logger.warning(f"Expected engine file not found at either {default_engine_path} or {final_engine_path}")
                    else:
                        logger.debug("default_engine_path == final_engine_path; no move needed")
                except Exception as move_e:
                    logger.exception(f"Failed while moving engine file: {move_e}")

                logger.info(f"Export completed: file saved at {final_engine_path}")
                self.log_signal.emit(f"Export completed: {final_engine_path}\n")
                self.finished_signal.emit(True, final_engine_path)
                return

        except Exception as e:
            # log full traceback
            logger.exception(f"Export failed with exception: {e}")
            self.log_signal.emit(f"Export failed: {e}\n")
            self.finished_signal.emit(False, str(e))

    def stop(self):
        logger.info("Stop requested for ExportThread")
        self._stop_requested = True
        if self.process and self.process.poll() is None:
            try:
                self.process.kill()
                logger.info("Process killed by stop()")
            except Exception as e:
                logger.exception(f"Error killing process in stop(): {e}")
