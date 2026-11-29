import json
import os
import sys
import uuid
from datetime import date, datetime

from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QApplication,
    QComboBox,
    QDateEdit,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSizePolicy,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QVBoxLayout,
    QWidget,
    QHeaderView,
)


APP_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(APP_DIR, "tasks_data.json")
STATUSES = ["Belum dimulai", "Sedang dikerjakan", "Selesai"]
PRIORITIES = ["Rendah", "Sedang", "Tinggi"]


STYLESHEET = """
* {
    font-family: 'Segoe UI', 'Arial';
    color: #243047;
}
QMainWindow, QWidget#contentArea {
    background: #F4F6FB;
}
QWidget#sidebar {
    background: #18233D;
}
QLabel#brand {
    color: #FFFFFF;
    font-size: 20px;
    font-weight: 800;
    letter-spacing: 1px;
}
QLabel#brandCaption {
    color: #9EABC8;
    font-size: 10px;
    letter-spacing: 2px;
}
QLabel#sideSection {
    color: #8290B0;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.4px;
    padding: 18px 10px 7px 10px;
}
QPushButton#navButton {
    color: #C6CEE0;
    background: transparent;
    border: none;
    text-align: left;
    padding: 12px 14px;
    border-radius: 10px;
    font-size: 13px;
    font-weight: 600;
}
QPushButton#navButton:hover {
    background: #263453;
    color: white;
}
QPushButton#navButton:checked {
    background: #6558D3;
    color: white;
}
QLabel#sideNoteTitle {
    color: white;
    font-size: 13px;
    font-weight: 700;
}
QLabel#sideNote {
    color: #AEB9D0;
    font-size: 11px;
    line-height: 1.4;
}
QLabel#pageTitle {
    color: #1E2942;
    font-size: 27px;
    font-weight: 800;
}
QLabel#pageSubtitle {
    color: #8791A7;
    font-size: 12px;
}
QLabel#datePill {
    background: white;
    color: #59647D;
    border: 1px solid #E7EAF2;
    border-radius: 10px;
    padding: 10px 14px;
    font-size: 11px;
    font-weight: 700;
}
QFrame#statCard, QFrame#panel, QFrame#editorPanel {
    background: white;
    border: 1px solid #E9ECF3;
    border-radius: 15px;
}
QLabel#statCaption {
    color: #8B94A8;
    font-size: 11px;
    font-weight: 600;
}
QLabel#statValue {
    color: #202B45;
    font-size: 25px;
    font-weight: 800;
}
QLabel#statAccent {
    color: #695DD4;
    font-size: 11px;
    font-weight: 700;
}
QLabel#sectionTitle {
    color: #202B45;
    font-size: 16px;
    font-weight: 800;
}
QLabel#mutedText {
    color: #929BAE;
    font-size: 11px;
}
QLineEdit, QComboBox, QDateEdit, QTextEdit {
    background: #F8F9FC;
    border: 1px solid #E6EAF2;
    border-radius: 8px;
    padding: 9px 10px;
    color: #26324B;
    font-size: 11px;
    selection-background-color: #695DD4;
}
QLineEdit:focus, QComboBox:focus, QDateEdit:focus, QTextEdit:focus {
    border: 1px solid #8176E5;
    background: white;
}
QComboBox::drop-down, QDateEdit::drop-down {
    border: none;
    width: 24px;
}
QPushButton#primaryButton {
    background: #695DD4;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 11px 15px;
    font-size: 11px;
    font-weight: 700;
}
QPushButton#primaryButton:hover { background: #584BC2; }
QPushButton#secondaryButton {
    background: #F0EEFF;
    color: #6256CB;
    border: 1px solid #E5E1FF;
    border-radius: 9px;
    padding: 10px 13px;
    font-size: 11px;
    font-weight: 700;
}
QPushButton#secondaryButton:hover { background: #E7E3FF; }
QPushButton#dangerButton {
    background: #FFF0F0;
    color: #D45F68;
    border: 1px solid #FFE0E1;
    border-radius: 9px;
    padding: 10px 13px;
    font-size: 11px;
    font-weight: 700;
}
QPushButton#dangerButton:hover { background: #FFE4E5; }
QTableWidget {
    background: white;
    border: none;
    gridline-color: #F0F2F7;
    selection-background-color: #F0EEFF;
    selection-color: #28334D;
    font-size: 11px;
    outline: none;
}
QTableWidget::item {
    padding: 9px 6px;
    border-bottom: 1px solid #F0F2F7;
}
QTableWidget::item:selected {
    background: #F0EEFF;
    color: #28334D;
}
QHeaderView::section {
    background: #F8F9FC;
    color: #8B94A8;
    border: none;
    border-bottom: 1px solid #E9ECF3;
    padding: 11px 7px;
    font-size: 10px;
    font-weight: 800;
}
QScrollBar:vertical {
    background: transparent;
    width: 7px;
    margin: 2px;
}
QScrollBar::handle:vertical {
    background: #D8DCE8;
    border-radius: 3px;
    min-height: 25px;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0px; }
QLabel#footerStatus {
    color: #929BAE;
    font-size: 10px;
}
"""


class TaskPlanner(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Task Planner for Student")
        self.resize(1280, 800)
        self.setMinimumSize(1040, 680)
        self.tasks = self.load_tasks()
        self.selected_task_id = None
        self.current_filter = "Semua tugas"
        self.build_ui()
        self.refresh_table()
        self.refresh_stats()

    # ---------- DATA ----------
    def load_tasks(self):
        if not os.path.exists(DATA_FILE):
            return []
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)
            if isinstance(data, list):
                return [item for item in data if isinstance(item, dict) and item.get("id")]
        except (OSError, json.JSONDecodeError):
            QMessageBox.warning(
                self,
                "Data tidak dapat dibaca",
                "File tasks_data.json tidak dapat dibaca. Aplikasi akan dibuka dengan daftar tugas kosong.",
            )
        return []

    def save_data(self):
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as file:
                json.dump(self.tasks, file, ensure_ascii=False, indent=4)
            return True
        except OSError as error:
            QMessageBox.critical(self, "Gagal menyimpan", f"Data tugas tidak dapat disimpan.\n{error}")
            return False

    @staticmethod
    def is_overdue(task):
        try:
            due = date.fromisoformat(task.get("deadline", ""))
            return due < date.today() and task.get("status") != "Selesai"
        except ValueError:
            return False

    # ---------- UI ----------
    def build_ui(self):
        root = QWidget()
        root_layout = QHBoxLayout(root)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        sidebar = self.build_sidebar()
        root_layout.addWidget(sidebar)

        content = QWidget()
        content.setObjectName("contentArea")
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(28, 24, 28, 20)
        content_layout.setSpacing(18)

        # Header
        header = QHBoxLayout()
        title_box = QVBoxLayout()
        title = QLabel("Task Planner")
        title.setObjectName("pageTitle")
        subtitle = QLabel("Rencanakan tugasmu. Selesaikan satu per satu. ✦")
        subtitle.setObjectName("pageSubtitle")
        title_box.addWidget(title)
        title_box.addWidget(subtitle)
        header.addLayout(title_box)
        header.addStretch()
        self.date_pill = QLabel(datetime.now().strftime("%A, %d %B %Y"))
        self.date_pill.setObjectName("datePill")
        header.addWidget(self.date_pill, alignment=Qt.AlignTop)
        content_layout.addLayout(header)

        # Statistics
        stats_layout = QGridLayout()
        stats_layout.setSpacing(12)
        self.stat_total = self.make_stat_card("TOTAL TUGAS", "0", "Semua tugasmu")
        self.stat_active = self.make_stat_card("SEDANG BERJALAN", "0", "Perlu diselesaikan")
        self.stat_done = self.make_stat_card("SELESAI", "0", "Pencapaianmu sejauh ini")
        self.stat_overdue = self.make_stat_card("TERLAMBAT", "0", "Cek deadline tugas")
        stats_layout.addWidget(self.stat_total, 0, 0)
        stats_layout.addWidget(self.stat_active, 0, 1)
        stats_layout.addWidget(self.stat_done, 0, 2)
        stats_layout.addWidget(self.stat_overdue, 0, 3)
        content_layout.addLayout(stats_layout)

        workspace = QHBoxLayout()
        workspace.setSpacing(16)
        workspace.addWidget(self.build_task_panel(), 7)
        workspace.addWidget(self.build_editor_panel(), 4)
        content_layout.addLayout(workspace, 1)

        self.footer = QLabel("Siap mengatur jadwal belajarmu ✨")
        self.footer.setObjectName("footerStatus")
        content_layout.addWidget(self.footer)

        root_layout.addWidget(content, 1)
        self.setCentralWidget(root)

    def build_sidebar(self):
        sidebar = QWidget()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(218)
        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(18, 25, 18, 20)
        layout.setSpacing(8)

        brand = QLabel("✦ STUDYFLOW")
        brand.setObjectName("brand")
        caption = QLabel("STUDENT TASK MANAGER")
        caption.setObjectName("brandCaption")
        layout.addWidget(brand)
        layout.addWidget(caption)

        section = QLabel("WORKSPACE")
        section.setObjectName("sideSection")
        layout.addWidget(section)

        self.nav_all = self.make_nav_button("▦   Semua tugas", "Semua tugas", checked=True)
        self.nav_pending = self.make_nav_button("◷   Belum selesai", "Belum selesai")
        self.nav_done = self.make_nav_button("✓   Tugas selesai", "Selesai")
        layout.addWidget(self.nav_all)
        layout.addWidget(self.nav_pending)
        layout.addWidget(self.nav_done)

        layout.addStretch()

        note_card = QFrame()
        note_card.setStyleSheet(
            "QFrame { background: #253252; border: 1px solid #344365; border-radius: 13px; }"
        )
        note_layout = QVBoxLayout(note_card)
        note_layout.setContentsMargins(13, 14, 13, 14)
        note_title = QLabel("Sedikit demi sedikit")
        note_title.setObjectName("sideNoteTitle")
        note_text = QLabel("Tugas besar terasa lebih ringan saat kamu mulai dari satu langkah kecil.")
        note_text.setObjectName("sideNote")
        note_text.setWordWrap(True)
        note_layout.addWidget(note_title)
        note_layout.addWidget(note_text)
        layout.addWidget(note_card)

        self.nav_all.clicked.connect(lambda: self.set_filter("Semua tugas"))
        self.nav_pending.clicked.connect(lambda: self.set_filter("Belum selesai"))
        self.nav_done.clicked.connect(lambda: self.set_filter("Selesai"))
        return sidebar

    def make_nav_button(self, text, filter_value, checked=False):
        button = QPushButton(text)
        button.setObjectName("navButton")
        button.setCheckable(True)
        button.setChecked(checked)
        button.setCursor(Qt.PointingHandCursor)
        return button

    def make_stat_card(self, caption, value, hint):
        card = QFrame()
        card.setObjectName("statCard")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(16, 13, 16, 13)
        layout.setSpacing(3)
        cap = QLabel(caption)
        cap.setObjectName("statCaption")
        number = QLabel(value)
        number.setObjectName("statValue")
        small = QLabel(hint)
        small.setObjectName("statAccent")
        layout.addWidget(cap)
        layout.addWidget(number)
        layout.addWidget(small)
        card.value_label = number
        return card

    def build_task_panel(self):
        panel = QFrame()
        panel.setObjectName("panel")
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(18, 17, 18, 15)
        layout.setSpacing(12)

        title_row = QHBoxLayout()
        title = QLabel("Daftar tugas")
        title.setObjectName("sectionTitle")
        self.task_count_label = QLabel("0 tugas")
        self.task_count_label.setObjectName("mutedText")
        title_row.addWidget(title)
        title_row.addStretch()
        title_row.addWidget(self.task_count_label)
        layout.addLayout(title_row)

        tools = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("⌕  Cari nama tugas atau mata pelajaran...")
        self.search_input.textChanged.connect(self.refresh_table)
        self.filter_combo = QComboBox()
        self.filter_combo.addItems(["Semua tugas", "Belum dimulai", "Sedang dikerjakan", "Selesai", "Terlambat"])
        self.filter_combo.setMinimumWidth(145)
        self.filter_combo.currentTextChanged.connect(self.on_combo_filter_changed)
        tools.addWidget(self.search_input, 1)
        tools.addWidget(self.filter_combo)
        layout.addLayout(tools)

        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["NAMA TUGAS", "MAPEL", "DEADLINE", "PRIORITAS", "STATUS"])
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.verticalHeader().setVisible(False)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(4, QHeaderView.ResizeToContents)
        self.table.setMinimumHeight(300)
        self.table.itemSelectionChanged.connect(self.on_task_selected)
        layout.addWidget(self.table, 1)

        actions = QHBoxLayout()
        self.complete_button = QPushButton("✓  Tandai selesai")
        self.complete_button.setObjectName("secondaryButton")
        self.delete_button = QPushButton("Hapus tugas")
        self.delete_button.setObjectName("dangerButton")
        self.complete_button.clicked.connect(self.mark_completed)
        self.delete_button.clicked.connect(self.delete_task)
        actions.addWidget(self.complete_button)
        actions.addStretch()
        actions.addWidget(self.delete_button)
        layout.addLayout(actions)
        return panel

    def build_editor_panel(self):
        panel = QFrame()
        panel.setObjectName("editorPanel")
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(18, 17, 18, 17)
        layout.setSpacing(10)

        heading_row = QHBoxLayout()
        self.editor_heading = QLabel("Tambah tugas baru")
        self.editor_heading.setObjectName("sectionTitle")
        heading_row.addWidget(self.editor_heading)
        heading_row.addStretch()
        layout.addLayout(heading_row)

        intro = QLabel("Isi detail tugas agar semuanya tertata.")
        intro.setObjectName("mutedText")
        layout.addWidget(intro)

        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Contoh: Makalah tentang ekosistem")
        layout.addWidget(self.form_label("NAMA TUGAS"))
        layout.addWidget(self.title_input)

        self.subject_input = QLineEdit()
        self.subject_input.setPlaceholderText("Contoh: Biologi")
        layout.addWidget(self.form_label("MATA PELAJARAN"))
        layout.addWidget(self.subject_input)

        pair = QHBoxLayout()
        left = QVBoxLayout()
        right = QVBoxLayout()
        self.deadline_input = QDateEdit()
        self.deadline_input.setCalendarPopup(True)
        self.deadline_input.setDisplayFormat("dd MMM yyyy")
        self.deadline_input.setDate(QDate.currentDate())
        self.priority_input = QComboBox()
        self.priority_input.addItems(PRIORITIES)
        left.addWidget(self.form_label("DEADLINE"))
        left.addWidget(self.deadline_input)
        right.addWidget(self.form_label("PRIORITAS"))
        right.addWidget(self.priority_input)
        pair.addLayout(left)
        pair.addLayout(right)
        layout.addLayout(pair)

        self.status_input = QComboBox()
        self.status_input.addItems(STATUSES)
        layout.addWidget(self.form_label("STATUS TUGAS"))
        layout.addWidget(self.status_input)

        self.description_input = QTextEdit()
        self.description_input.setPlaceholderText("Catatan tambahan, instruksi guru, atau hal yang perlu disiapkan...")
        self.description_input.setFixedHeight(105)
        layout.addWidget(self.form_label("CATATAN (OPSIONAL)"))
        layout.addWidget(self.description_input)

        layout.addStretch(1)

        self.save_button = QPushButton("✦  Simpan tugas")
        self.save_button.setObjectName("primaryButton")
        self.save_button.setCursor(Qt.PointingHandCursor)
        self.save_button.clicked.connect(self.save_task)
        self.clear_button = QPushButton("Bersihkan form")
        self.clear_button.setObjectName("secondaryButton")
        self.clear_button.clicked.connect(self.clear_editor)
        layout.addWidget(self.save_button)
        layout.addWidget(self.clear_button)
        return panel

    @staticmethod
    def form_label(text):
        label = QLabel(text)
        label.setStyleSheet("color: #8993A8; font-size: 9px; font-weight: 800; letter-spacing: 1px;")
        return label

    # ---------- TASK ACTIONS ----------
    def set_filter(self, filter_value):
        self.current_filter = filter_value
        self.nav_all.setChecked(filter_value == "Semua tugas")
        self.nav_pending.setChecked(filter_value == "Belum selesai")
        self.nav_done.setChecked(filter_value == "Selesai")
        self.filter_combo.setCurrentText("Semua tugas")
        self.refresh_table()

    def on_combo_filter_changed(self, _value):
        # Saat filter dropdown dipakai, lepaskan filter dari tombol sidebar.
        self.current_filter = "Semua tugas"
        self.nav_all.setChecked(True)
        self.nav_pending.setChecked(False)
        self.nav_done.setChecked(False)
        self.refresh_table()

    def filtered_tasks(self):
        query = self.search_input.text().strip().lower()
        filter_value = self.filter_combo.currentText()
        visible = []
        for task in self.tasks:
            if query and query not in task.get("title", "").lower() and query not in task.get("subject", "").lower():
                continue

            if self.current_filter == "Belum selesai" and task.get("status") == "Selesai":
                continue
            if self.current_filter == "Selesai" and task.get("status") != "Selesai":
                continue

            if filter_value == "Belum dimulai" and task.get("status") != "Belum dimulai":
                continue
            if filter_value == "Sedang dikerjakan" and task.get("status") != "Sedang dikerjakan":
                continue
            if filter_value == "Selesai" and task.get("status") != "Selesai":
                continue
            if filter_value == "Terlambat" and not self.is_overdue(task):
                continue
            visible.append(task)

        visible.sort(key=lambda item: (item.get("deadline", "9999-12-31"), item.get("title", "").lower()))
        return visible

    def refresh_table(self, *_args, select_id=None):
        if not hasattr(self, "table"):
            return
        visible = self.filtered_tasks()
        self.table.blockSignals(True)
        self.table.setRowCount(len(visible))
        selected_row = -1

        for row, task in enumerate(visible):
            title_item = QTableWidgetItem(task.get("title", "Tanpa judul"))
            title_item.setData(Qt.UserRole, task.get("id"))
            subject_item = QTableWidgetItem(task.get("subject", "Umum"))
            try:
                due_date = date.fromisoformat(task.get("deadline", ""))
                due_text = due_date.strftime("%d %b %Y")
            except ValueError:
                due_text = "—"
            deadline_item = QTableWidgetItem(due_text)
            priority_item = QTableWidgetItem(task.get("priority", "Sedang"))
            status_text = "Terlambat" if self.is_overdue(task) else task.get("status", "Belum dimulai")
            status_item = QTableWidgetItem(status_text)

            if task.get("priority") == "Tinggi":
                priority_item.setForeground(Qt.darkRed)
            elif task.get("priority") == "Rendah":
                priority_item.setForeground(Qt.darkGreen)
            if status_text == "Selesai":
                status_item.setForeground(Qt.darkGreen)
            elif status_text == "Terlambat":
                status_item.setForeground(Qt.red)
            elif status_text == "Sedang dikerjakan":
                status_item.setForeground(Qt.darkBlue)

            for col, item in enumerate([title_item, subject_item, deadline_item, priority_item, status_item]):
                self.table.setItem(row, col, item)

            if select_id and task.get("id") == select_id:
                selected_row = row

        self.table.blockSignals(False)
        self.task_count_label.setText(f"{len(visible)} tugas")

        if selected_row >= 0:
            self.table.selectRow(selected_row)
        elif self.table.rowCount() > 0:
            self.table.selectRow(0)
        else:
            self.selected_task_id = None

    def on_task_selected(self):
        selected = self.table.selectedItems()
        if not selected:
            return
        task_id = selected[0].data(Qt.UserRole)
        task = next((item for item in self.tasks if item.get("id") == task_id), None)
        if task:
            self.selected_task_id = task_id
            self.editor_heading.setText("Edit detail tugas")
            self.save_button.setText("✦  Perbarui tugas")
            self.title_input.setText(task.get("title", ""))
            self.subject_input.setText(task.get("subject", ""))
            parsed = QDate.fromString(task.get("deadline", ""), "yyyy-MM-dd")
            self.deadline_input.setDate(parsed if parsed.isValid() else QDate.currentDate())
            self.priority_input.setCurrentText(task.get("priority", "Sedang"))
            self.status_input.setCurrentText(task.get("status", "Belum dimulai"))
            self.description_input.setPlainText(task.get("description", ""))

    def save_task(self):
        title = self.title_input.text().strip()
        subject = self.subject_input.text().strip() or "Umum"
        if not title:
            QMessageBox.information(self, "Nama tugas belum diisi", "Masukkan nama tugas terlebih dahulu, ya.")
            self.title_input.setFocus()
            return

        task_data = {
            "title": title,
            "subject": subject,
            "deadline": self.deadline_input.date().toString("yyyy-MM-dd"),
            "priority": self.priority_input.currentText(),
            "status": self.status_input.currentText(),
            "description": self.description_input.toPlainText().strip(),
        }

        if self.selected_task_id:
            task = next((item for item in self.tasks if item.get("id") == self.selected_task_id), None)
            if task:
                task.update(task_data)
                task_id = task["id"]
            else:
                task_id = str(uuid.uuid4())
                task_data["id"] = task_id
                self.tasks.append(task_data)
        else:
            task_id = str(uuid.uuid4())
            task_data["id"] = task_id
            self.tasks.append(task_data)

        if self.save_data():
            self.current_filter = "Semua tugas"
            self.filter_combo.setCurrentText("Semua tugas")
            self.nav_all.setChecked(True)
            self.nav_pending.setChecked(False)
            self.nav_done.setChecked(False)
            self.refresh_table(select_id=task_id)
            self.refresh_stats()
            self.footer.setText("Tugas berhasil disimpan. Semangat! ✨")

    def clear_editor(self):
        self.selected_task_id = None
        self.table.clearSelection()
        self.editor_heading.setText("Tambah tugas baru")
        self.save_button.setText("✦  Simpan tugas")
        self.title_input.clear()
        self.subject_input.clear()
        self.deadline_input.setDate(QDate.currentDate())
        self.priority_input.setCurrentText("Sedang")
        self.status_input.setCurrentText("Belum dimulai")
        self.description_input.clear()
        self.footer.setText("Form siap untuk tugas baru.")

    def selected_task(self):
        if not self.selected_task_id:
            QMessageBox.information(self, "Pilih tugas", "Pilih salah satu tugas dari daftar terlebih dahulu.")
            return None
        return next((item for item in self.tasks if item.get("id") == self.selected_task_id), None)

    def delete_task(self):
        task = self.selected_task()
        if not task:
            return
        answer = QMessageBox.question(
            self,
            "Hapus tugas",
            f'Yakin ingin menghapus "{task.get("title", "tugas ini")}"?',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if answer == QMessageBox.Yes:
            self.tasks = [item for item in self.tasks if item.get("id") != self.selected_task_id]
            if self.save_data():
                self.clear_editor()
                self.refresh_table()
                self.refresh_stats()
                self.footer.setText("Tugas berhasil dihapus.")

    def mark_completed(self):
        task = self.selected_task()
        if not task:
            return
        task["status"] = "Selesai"
        if self.save_data():
            task_id = task["id"]
            self.current_filter = "Semua tugas"
            self.filter_combo.setCurrentText("Semua tugas")
            self.nav_all.setChecked(True)
            self.nav_pending.setChecked(False)
            self.nav_done.setChecked(False)
            self.refresh_table(select_id=task_id)
            self.refresh_stats()
            self.footer.setText("Satu tugas lagi berhasil dituntaskan. Nice work! ✨")

    def refresh_stats(self):
        total = len(self.tasks)
        done = sum(1 for task in self.tasks if task.get("status") == "Selesai")
        active = sum(1 for task in self.tasks if task.get("status") == "Sedang dikerjakan")
        overdue = sum(1 for task in self.tasks if self.is_overdue(task))
        self.stat_total.value_label.setText(str(total))
        self.stat_active.value_label.setText(str(active))
        self.stat_done.value_label.setText(str(done))
        self.stat_overdue.value_label.setText(str(overdue))


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setStyleSheet(STYLESHEET)
    window = TaskPlanner()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
