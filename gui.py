from PyQt6.QtWidgets import (QApplication, QWidget, QLabel,
                             QVBoxLayout, QDateTimeEdit, QLineEdit, QTextEdit, QSpacerItem, QSizePolicy)
from PyQt6.QtCore import QDateTime
import sys


class ReminderApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Add Reminder")
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()

        # Event date and time
        self.datetime_label = QLabel("Event Date and Time")
        self.datetime_picker = QDateTimeEdit()
        self.datetime_picker.setDateTime(QDateTime.currentDateTime())
        self.datetime_picker.setCalendarPopup(True)

        layout.addWidget(self.datetime_label)
        layout.addWidget(self.datetime_picker)

        # Email
        self.email_label = QLabel("Email")
        self.email_input = QLineEdit("test@gmail.com")
        layout.addWidget(self.email_label)
        layout.addWidget(self.email_input)

        # Reminder
        self.reminder_label = QLabel("Reminder")
        self.remnder_input = QTextEdit("Pay Rent")
        layout.addWidget(self.reminder_label)
        layout.addWidget(self.remnder_input)

        # Repeat Interval
        self.repeat_interval_label = QLabel("Repeat Interval")
        self.repeat_interval_input = QLineEdit()
        self.repeat_interval_input.setPlaceholderText("e.g., 1d, 2w, 3m")
        layout.addWidget(self.repeat_interval_label)
        layout.addWidget(self.repeat_interval_input)

        # adding spaces between elements.
        # By QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding define
        # the responsive when the window is resized by the user
        layout.addSpacerItem(QSpacerItem(20,40,QSizePolicy.Policy.Minimum,
                                         QSizePolicy.Policy.Expanding))

        self.setLayout(layout)


app = QApplication(sys.argv)
window = ReminderApp()
window.show()
sys.exit(app.exec())
