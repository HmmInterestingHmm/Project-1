from logic import *

def main() -> None:
    """
    Method to run the voting application
    :return: None
    """
    application = QApplication([])
    window = Logic()
    window.show()
    application.exec()

if __name__ == '__main__':
    main()