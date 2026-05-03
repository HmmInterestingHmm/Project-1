import csv
from PyQt6.QtWidgets import *
from gui import *
import re

class Logic(QMainWindow, Ui_main_window):
    """
    A class to run the voting application
    """
    ISABELLA = 0
    GENJI = 0
    HANNAH = 0
    isabella = 0
    genji = 0
    hannah = 0
    total = 0
    id_list = []

    def __init__(self) -> None:
        """
        Method to set up initial variables and buttons
        """
        super().__init__()
        self.setupUi(self)

        self.submit_button.clicked.connect(lambda : self.submit())

        self.clear_button.clicked.connect(lambda : self.clear())

    def submit(self) -> None:
        """
        Method to submit and count votes in the application
        :return: None
        """
        try:
            num_id = int(self.id_num.text())
            if num_id in self.id_list:
                raise TypeError
            str_id = str(self.id_num.text())
            if re.fullmatch(r"/d{8}", str_id):
                raise TypeError

            if self.opt1.isChecked():
                Logic.ISABELLA = 1
            elif self.opt2.isChecked():
                Logic.GENJI = 1
            elif self.opt3.isChecked():
                Logic.HANNAH = 1

            if Logic.ISABELLA ==  0 and Logic.GENJI == 0 and Logic.HANNAH == 0:
                raise TypeError

        except ValueError:
            self.outcome_label.setStyleSheet("color: red")
            font = QtGui.QFont()
            font.setPointSize(14)
            self.outcome_label.setFont(font)
            self.outcome_label.setText("Error!\nPlease enter a number")

            self.id_num.clear()

            self.opt1.setAutoExclusive(False)
            self.opt1.setChecked(False)
            self.opt1.setAutoExclusive(True)

            self.opt2.setAutoExclusive(False)
            self.opt2.setChecked(False)
            self.opt2.setAutoExclusive(True)

            self.opt3.setAutoExclusive(False)
            self.opt3.setChecked(False)
            self.opt3.setAutoExclusive(True)

        except TypeError:
            self.outcome_label.setStyleSheet("color: red")
            font = QtGui.QFont()
            font.setPointSize(14)
            self.outcome_label.setFont(font)
            self.outcome_label.setText("Error!\n1.)Have a unique 8-numbered ID\n2.)Vote for someone")

            self.id_num.clear()

            self.opt1.setAutoExclusive(False)
            self.opt1.setChecked(False)
            self.opt1.setAutoExclusive(True)

            self.opt2.setAutoExclusive(False)
            self.opt2.setChecked(False)
            self.opt2.setAutoExclusive(True)

            self.opt3.setAutoExclusive(False)
            self.opt3.setChecked(False)
            self.opt3.setAutoExclusive(True)
        else:
            self.id_list.append(num_id)
            self.id_num.clear()
            if Logic.ISABELLA == 1:
                self.isabella += 1
                Logic.ISABELLA = 0
                self.opt1.setAutoExclusive(False)
                self.opt1.setChecked(False)
                self.opt1.setAutoExclusive(True)
            elif Logic.GENJI == 1:
                self.genji += 1
                Logic.GENJI = 0
                self.opt2.setAutoExclusive(False)
                self.opt2.setChecked(False)
                self.opt2.setAutoExclusive(True)
            elif Logic.HANNAH == 1:
                self.hannah += 1
                Logic.HANNAH = 0
                self.opt3.setAutoExclusive(False)
                self.opt3.setChecked(False)
                self.opt3.setAutoExclusive(True)

            self.outcome_label.setStyleSheet("color: black")
            font = QtGui.QFont()
            font.setPointSize(14)
            self.outcome_label.setFont(font)
            self.total = self.isabella + self.genji + self.hannah
            opt1_percent =(self.isabella/self.total)*100
            opt2_percent =(self.genji/self.total)*100
            opt3_percent =(self.hannah/self.total)*100
            self.outcome_label.setText(f"Isabella ({self.isabella}) - {opt1_percent:.2f}%\nGenji ({self.genji}) - {opt2_percent:.2f}%\nHannah ({self.hannah}) - {opt3_percent:.2f}%\nTotal Votes - {self.total}")

            with open("output.csv", 'w', newline='') as csvfile:
                writer = csv.writer(csvfile)
                header = ["Isabella", "Genji", "Hannah", "Total Votes"]
                writer.writerow(header)
                votes = [self.isabella, self.genji, self.hannah, self.total ]
                writer.writerow(votes)

    def clear(self) -> None:
        """
        Method to clear the screen
        :return: None
        """
        self.outcome_label.setStyleSheet("color: black")
        self.outcome_label.setText("")
        self.id_num.clear()

        self.opt1.setAutoExclusive(False)
        self.opt1.setChecked(False)
        self.opt1.setAutoExclusive(True)

        self.opt2.setAutoExclusive(False)
        self.opt2.setChecked(False)
        self.opt2.setAutoExclusive(True)

        self.opt3.setAutoExclusive(False)
        self.opt3.setChecked(False)
        self.opt3.setAutoExclusive(True)










