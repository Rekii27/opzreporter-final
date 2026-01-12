import sys
import mysql.connector
from PyQt5 import QtWidgets, QtCore

# ================= MYSQL =================
def conn_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="opz_reporter"
    )

def info(msg):
    QtWidgets.QMessageBox.information(None, "Info", msg)

# ================= UTIL =================
def opz_label(opz_id: int) -> str:
    return f"OPZ-{opz_id:03d}"

def parse_opz(label: str) -> int:
    return int(label.replace("OPZ-", ""))

# ================= DIALOG BASE =================
class BaseDialog(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedWidth(380)
        self.layout = QtWidgets.QFormLayout(self)

        # OPZ
        self.cb_opz = QtWidgets.QComboBox()
        self.load_opz()
        self.layout.addRow("Organisasi (OPZ)", self.cb_opz)

        # Percent
        self.sp_percent = QtWidgets.QSpinBox()
        self.sp_percent.setRange(0, 100)
        self.sp_percent.setSuffix(" %")
        self.layout.addRow("Persentase", self.sp_percent)

        # Date
        self.dt = QtWidgets.QDateEdit(QtCore.QDate.currentDate())
        self.dt.setCalendarPopup(True)
        self.layout.addRow("Tanggal", self.dt)

        # Buttons
        self.btns = QtWidgets.QDialogButtonBox(
            QtWidgets.QDialogButtonBox.Save | QtWidgets.QDialogButtonBox.Cancel
        )
        self.layout.addRow(self.btns)
        self.btns.accepted.connect(self.accept)
        self.btns.rejected.connect(self.reject)

    def load_opz(self):
        conn = conn_db()
        c = conn.cursor()
        c.execute("SELECT id, name FROM organizations ORDER BY id")
        rows = c.fetchall()
        conn.close()
        self.cb_opz.clear()
        for i, name in rows:
            self.cb_opz.addItem(f"{opz_label(i)} — {name}", i)

    def get_common(self):
        org_id = self.cb_opz.currentData()
        percent = self.sp_percent.value()
        date = self.dt.date().toString("yyyy-MM-dd")
        return org_id, percent, date

# ================= TRANSPARENCY DIALOG =================
class TransparencyDialog(BaseDialog):
    def __init__(self, parent=None, data=None):
        super().__init__(parent)
        self.setWindowTitle("Form Transparansi")
        self.cb_cat = QtWidgets.QComboBox()
        self.cb_cat.addItems(["Sangat Transparan", "Transparan", "Cukup Transparan", "Kurang Transparan"])
        self.layout.insertRow(2, "Kategori", self.cb_cat)

        if data:
            org_id, percent, category, date = data
            idx = self.cb_opz.findData(org_id)
            if idx >= 0: self.cb_opz.setCurrentIndex(idx)
            self.sp_percent.setValue(int(percent))
            self.cb_cat.setCurrentText(category)
            self.dt.setDate(QtCore.QDate.fromString(date, "yyyy-MM-dd"))

    def get(self):
        org_id, percent, date = self.get_common()
        return org_id, percent, self.cb_cat.currentText(), date

# ================= ACCOUNTABILITY DIALOG =================
class AccountabilityDialog(BaseDialog):
    def __init__(self, parent=None, data=None):
        super().__init__(parent)
        self.setWindowTitle("Form Akuntabilitas")
        self.cb_lvl = QtWidgets.QComboBox()
        self.cb_lvl.addItems(["Sangat Akuntabel", "Akuntabel", "Cukup Akuntabel", "Kurang Akuntabel"])
        self.layout.insertRow(2, "Level", self.cb_lvl)

        if data:
            org_id, percent, level, date = data
            idx = self.cb_opz.findData(org_id)
            if idx >= 0: self.cb_opz.setCurrentIndex(idx)
            self.sp_percent.setValue(int(percent))
            self.cb_lvl.setCurrentText(level)
            self.dt.setDate(QtCore.QDate.fromString(date, "yyyy-MM-dd"))

    def get(self):
        org_id, percent, date = self.get_common()
        return org_id, percent, self.cb_lvl.currentText(), date

# ================= MAIN =================
class Main(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("OPZReporter – STEP 5 (CRUD Transparansi & Akuntabilitas)")
        self.resize(1200, 720)
        self.build_ui()
        self.load_all()
        self.apply_style()

    # ================= UI =================
    def build_ui(self):
        central = QtWidgets.QWidget()
        self.setCentralWidget(central)
        v = QtWidgets.QVBoxLayout(central)
        v.setContentsMargins(14, 14, 14, 14)

        header = QtWidgets.QLabel("📊 CRUD Transparansi & Akuntabilitas OPZ")
        header.setStyleSheet("background:#111827;color:#fff;font-size:20px;font-weight:600;padding:10px;border-radius:6px;")
        v.addWidget(header)

        self.tabs = QtWidgets.QTabWidget()
        v.addWidget(self.tabs)

        # Transparansi
        self.tbl_tr = self.make_table(["Kode OPZ", "Nama OPZ", "Persentase", "Kategori", "Tanggal"])
        self.tabs.addTab(self.wrap_tab(self.tbl_tr, self.tr_toolbar()), "Transparansi")

        # Akuntabilitas
        self.tbl_ak = self.make_table(["Kode OPZ", "Nama OPZ", "Persentase", "Level", "Tanggal"])
        self.tabs.addTab(self.wrap_tab(self.tbl_ak, self.ak_toolbar()), "Akuntabilitas")

    def make_table(self, headers):
        t = QtWidgets.QTableWidget()
        t.setColumnCount(len(headers))
        t.setHorizontalHeaderLabels(headers)
        t.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        t.verticalHeader().setVisible(False)
        t.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        t.setAlternatingRowColors(True)
        return t

    def wrap_tab(self, table, toolbar):
        w = QtWidgets.QWidget()
        l = QtWidgets.QVBoxLayout(w)
        l.addLayout(toolbar)
        l.addWidget(table)
        return w

    def tr_toolbar(self):
        h = QtWidgets.QHBoxLayout()
        for text, fn in [("Tambah", self.tr_add), ("Ubah", self.tr_edit), ("Hapus", self.tr_del), ("Refresh", self.load_tr)]:
            b = QtWidgets.QPushButton(text)
            b.clicked.connect(fn)
            h.addWidget(b)
        h.addStretch()
        return h

    def ak_toolbar(self):
        h = QtWidgets.QHBoxLayout()
        for text, fn in [("Tambah", self.ak_add), ("Ubah", self.ak_edit), ("Hapus", self.ak_del), ("Refresh", self.load_ak)]:
            b = QtWidgets.QPushButton(text)
            b.clicked.connect(fn)
            h.addWidget(b)
        h.addStretch()
        return h

    # ================= LOAD =================
    def load_all(self):
        self.load_tr()
        self.load_ak()

    def load_tr(self):
        conn = conn_db()
        c = conn.cursor()
        c.execute("""
            SELECT o.id, o.name, t.percent, t.category, t.date
            FROM transparency t JOIN organizations o ON t.org_id=o.id
            ORDER BY t.date DESC
        """)
        rows = c.fetchall()
        conn.close()
        self.fill(self.tbl_tr, rows)

    def load_ak(self):
        conn = conn_db()
        c = conn.cursor()
        c.execute("""
            SELECT o.id, o.name, a.percent, a.level, a.date
            FROM accountability a JOIN organizations o ON a.org_id=o.id
            ORDER BY a.date DESC
        """)
        rows = c.fetchall()
        conn.close()
        self.fill(self.tbl_ak, rows)

    def fill(self, tbl, rows):
        tbl.setRowCount(len(rows))
        for r, row in enumerate(rows):
            for i, val in enumerate(row):
                if i == 0:
                    item = QtWidgets.QTableWidgetItem(opz_label(val))
                else:
                    item = QtWidgets.QTableWidgetItem(str(val))
                item.setTextAlignment(QtCore.Qt.AlignCenter)
                item.setFlags(item.flags() & ~QtCore.Qt.ItemIsEditable)
                tbl.setItem(r, i, item)

    def selected(self, tbl):
        row = tbl.currentRow()
        if row < 0: return None
        kode = tbl.item(row, 0).text()
        name = tbl.item(row, 1).text()
        percent = int(tbl.item(row, 2).text())
        extra = tbl.item(row, 3).text()
        date = tbl.item(row, 4).text()
        return parse_opz(kode), percent, extra, date

    # ================= CRUD TRANSPARENCY =================
    def tr_add(self):
        d = TransparencyDialog(self)
        if d.exec_():
            org_id, percent, cat, date = d.get()
            conn = conn_db(); c = conn.cursor()
            c.execute("INSERT INTO transparency(org_id,percent,category,date) VALUES (%s,%s,%s,%s)",
                      (org_id, percent, cat, date))
            conn.commit(); conn.close()
            self.load_tr()

    def tr_edit(self):
        sel = self.selected(self.tbl_tr)
        if not sel: return info("Pilih data transparansi")
        d = TransparencyDialog(self, sel)
        if d.exec_():
            org_id, percent, cat, date = d.get()
            conn = conn_db(); c = conn.cursor()
            c.execute("""
                UPDATE transparency SET percent=%s, category=%s, date=%s
                WHERE org_id=%s AND date=%s
            """, (percent, cat, date, org_id, sel[3]))
            conn.commit(); conn.close()
            self.load_tr()

    def tr_del(self):
        sel = self.selected(self.tbl_tr)
        if not sel: return info("Pilih data transparansi")
        if QtWidgets.QMessageBox.question(self, "Hapus", "Yakin hapus data?") != QtWidgets.QMessageBox.Yes:
            return
        conn = conn_db(); c = conn.cursor()
        c.execute("DELETE FROM transparency WHERE org_id=%s AND date=%s", (sel[0], sel[3]))
        conn.commit(); conn.close()
        self.load_tr()

    # ================= CRUD ACCOUNTABILITY =================
    def ak_add(self):
        d = AccountabilityDialog(self)
        if d.exec_():
            org_id, percent, lvl, date = d.get()
            conn = conn_db(); c = conn.cursor()
            c.execute("INSERT INTO accountability(org_id,percent,level,date) VALUES (%s,%s,%s,%s)",
                      (org_id, percent, lvl, date))
            conn.commit(); conn.close()
            self.load_ak()

    def ak_edit(self):
        sel = self.selected(self.tbl_ak)
        if not sel: return info("Pilih data akuntabilitas")
        d = AccountabilityDialog(self, sel)
        if d.exec_():
            org_id, percent, lvl, date = d.get()
            conn = conn_db(); c = conn.cursor()
            c.execute("""
                UPDATE accountability SET percent=%s, level=%s, date=%s
                WHERE org_id=%s AND date=%s
            """, (percent, lvl, date, org_id, sel[3]))
            conn.commit(); conn.close()
            self.load_ak()

    def ak_del(self):
        sel = self.selected(self.tbl_ak)
        if not sel: return info("Pilih data akuntabilitas")
        if QtWidgets.QMessageBox.question(self, "Hapus", "Yakin hapus data?") != QtWidgets.QMessageBox.Yes:
            return
        conn = conn_db(); c = conn.cursor()
        c.execute("DELETE FROM accountability WHERE org_id=%s AND date=%s", (sel[0], sel[3]))
        conn.commit(); conn.close()
        self.load_ak()

    # ================= STYLE =================
    def apply_style(self):
        self.setStyleSheet("""
            QMainWindow { background:#020617; }
            QTableWidget { background:#020617; color:#e5e7eb; gridline-color:#334155; }
            QHeaderView::section { background:#0f172a; color:#f8fafc; padding:8px; font-weight:600; border:none; }
        """)

# ================= RUN =================
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    win = Main()
    win.show()
    sys.exit(app.exec_())
