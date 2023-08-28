from PySide6.QtWidgets import QApplication, QStyleFactory
from GUI_temp_IV_CV.GUI_main import MainWindow


if __name__ == '__main__':
    app = QApplication()
    app.setStyle(QStyleFactory.create('Fusion'))
    window = MainWindow()
    window.show()

    app.aboutToQuit.connect(window.environment_control.close_connections)

    try:
        app.exec()
    except BaseException as error:
        window.environment_control.close_connections()
        raise error
