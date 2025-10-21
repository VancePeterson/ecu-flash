import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QTreeWidget,
    QTreeWidgetItem, QStackedWidget, QLabel, QHBoxLayout
)
from PyQt6.QtGui import QPalette, QColor
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QTableWidget, QTableWidgetItem

class ECUMapEditor(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ECU Map Editor")
        self.setGeometry(200, 200, 1000, 600)
        self.set_dark_theme()

        layout = QHBoxLayout()

        self.tree = QTreeWidget()
        self.tree.setHeaderHidden(True)
        self.populate_tree()

        self.stack = QStackedWidget()
        self.pages = {}

        # Create placeholder pages
        self.add_page("Coil Dwell Time")
        self.add_page("Engine Temp Correction")
        self.add_page("Fuel Cyl 1")
        self.add_page("Fuel Cyl 2")
        self.add_page("Fuel Cyl 3")
        self.add_page("AFR Target")
        self.add_page("Injector Dead Time")
        self.add_page("Fuel Cut")
        self.add_page("Intake Air Temp Correction")
        self.add_page("Rev Limiter")
        self.add_page("Ignition Timing")
        self.add_page("Ignition vs Throttle")
        self.add_page("Idle Target")
        self.add_page("Throttle Response")

        self.tree.currentItemChanged.connect(self.change_page)

        layout.addWidget(self.tree, 1)
        layout.addWidget(self.stack, 4)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def set_dark_theme(self):
        dark_palette = QPalette()
        dark_palette.setColor(QPalette.ColorRole.Window, QColor(30, 30, 30))
        dark_palette.setColor(QPalette.ColorRole.WindowText, Qt.GlobalColor.white)
        dark_palette.setColor(QPalette.ColorRole.Base, QColor(20, 20, 20))
        dark_palette.setColor(QPalette.ColorRole.AlternateBase, QColor(40, 40, 40))
        dark_palette.setColor(QPalette.ColorRole.ToolTipBase, Qt.GlobalColor.white)
        dark_palette.setColor(QPalette.ColorRole.ToolTipText, Qt.GlobalColor.white)
        dark_palette.setColor(QPalette.ColorRole.Text, Qt.GlobalColor.white)
        dark_palette.setColor(QPalette.ColorRole.Button, QColor(45, 45, 45))
        dark_palette.setColor(QPalette.ColorRole.ButtonText, Qt.GlobalColor.white)
        dark_palette.setColor(QPalette.ColorRole.Highlight, QColor(70, 130, 180))
        dark_palette.setColor(QPalette.ColorRole.HighlightedText, Qt.GlobalColor.black)
        QApplication.instance().setPalette(dark_palette)

    def populate_tree(self):
        self.tree_items = {}

        self.tree_items["Coil Dwell Time"] = QTreeWidgetItem(["Coil Dwell Time"])
        self.tree_items["Engine Temp Correction"] = QTreeWidgetItem(["Engine Temp Correction"])

        fuel_parent = QTreeWidgetItem(["Fuel"])
        for name in ["Fuel Cyl 1", "Fuel Cyl 2", "Fuel Cyl 3", "AFR Target", "Injector Dead Time", "Fuel Cut"]:
            child = QTreeWidgetItem([name])
            fuel_parent.addChild(child)

        self.tree_items["Intake Air Temp Correction"] = QTreeWidgetItem(["Intake Air Temp Correction"])

        ign_parent = QTreeWidgetItem(["Ignition"])
        for name in ["Rev Limiter", "Ignition Timing", "Ignition vs Throttle"]:
            child = QTreeWidgetItem([name])
            ign_parent.addChild(child)

        self.tree_items["Idle Target"] = QTreeWidgetItem(["Idle Target"])
        self.tree_items["Throttle Response"] = QTreeWidgetItem(["Throttle Response"])

        self.tree.addTopLevelItem(self.tree_items["Coil Dwell Time"])
        self.tree.addTopLevelItem(self.tree_items["Engine Temp Correction"])
        self.tree.addTopLevelItem(fuel_parent)
        self.tree.addTopLevelItem(self.tree_items["Intake Air Temp Correction"])
        self.tree.addTopLevelItem(ign_parent)
        self.tree.addTopLevelItem(self.tree_items["Idle Target"])
        self.tree.addTopLevelItem(self.tree_items["Throttle Response"])

        # Ensure dropdowns start collapsed
        self.tree.collapseItem(fuel_parent)
        self.tree.collapseItem(ign_parent)


    def add_page(self, name):
        from PyQt6.QtWidgets import QHeaderView

        page_widget = QWidget()
        layout = QVBoxLayout()

        title = QLabel(name)
        title.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
        title.setStyleSheet("font-size: 24px; color: white; margin-top: 20px; margin-bottom: 10px;")
        layout.addWidget(title)

        # Define table headers for known pages
        rpm_headers = ["500", "1000", "1500", "2000", "2500", "3000", "3500", "4000",
                    "4500", "5000", "5500", "6000", "6500", "7000", "7500", "7999"]
        volt_rows = ["2", "8", "10", "12", "14", "16", "18"]

        pages_with_2d_tables = [
            "Coil Dwell Time",
            "Engine Temp Correction",
            "AFR Target",
            "Injector Dead Time",
            "Fuel Cut",
            "Intake Air Temp Correction",
            "Rev Limiter",
            "Ignition Timing",
            "Ignition vs Throttle",
            "Idle Target",
            "Throttle Response"
        ]

        if name in pages_with_2d_tables:
            table = QTableWidget()
            table.setColumnCount(len(rpm_headers))
            table.setRowCount(len(volt_rows))
            table.setHorizontalHeaderLabels(rpm_headers)
            table.setVerticalHeaderLabels(volt_rows)

            for row in range(len(volt_rows)):
                for col in range(len(rpm_headers)):
                    item = QTableWidgetItem("")
                    item.setForeground(Qt.GlobalColor.black)
                    table.setItem(row, col, item)

            table.setStyleSheet("""
                QTableWidget {
                    background-color: white;
                    color: black;
                    gridline-color: #333;
                }
                QHeaderView::section {
                    background-color: #dddddd;
                    color: black;
                    padding: 4px;
                    border: 1px solid #999;
                }
            """)
            table.horizontalHeader().setStretchLastSection(True)
            table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
            table.verticalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

            layout.addWidget(table)

        layout.addStretch()
        page_widget.setLayout(layout)
        self.stack.addWidget(page_widget)
        self.pages[name] = page_widget




    def change_page(self, current, previous):
        if current:
            name = current.text(0)
            if name in self.pages:
                self.stack.setCurrentWidget(self.pages[name])

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ECUMapEditor()
    window.show()
    sys.exit(app.exec())
