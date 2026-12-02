import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'YOUR_MYSQL_PASSWORD',
    'database': 'UniversityDB'
}

FONT_FAMILY = "Segoe UI"

COLOR_BG = "#EEF2F7"
COLOR_HEADER = "#0B1F3A"
COLOR_PRIMARY = "#1D4ED8"
COLOR_PRIMARY_HOVER = "#1E3A8A"
COLOR_DANGER = "#B91C1C"
COLOR_DANGER_HOVER = "#7F1D1D"
COLOR_NEUTRAL = "#DCE3EC"
COLOR_NEUTRAL_HOVER = "#C7D2E0"
COLOR_TEXT_DARK = "#0B1F3A"
COLOR_WHITE = "#FFFFFF"
COLOR_ROW_ALT = "#F4F7FB"
COLOR_CONSOLE_BG = "#0B1F3A"
COLOR_CONSOLE_TEXT = "#5EEAD4"


def get_connection():
    try:
        return mysql.connector.connect(**DB_CONFIG)
    except mysql.connector.Error as e:
        messagebox.showerror("Database Connection Error", f"Failed to connect to MySQL:\n{e}")
        return None


class ModernUniversityApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("University Management System | DBMS CIA 3")
        self.geometry("1150x780")
        self.configure(bg=COLOR_BG)

        self.style = ttk.Style(self)
        self.style.theme_use("clam")
        self.configure_styles()

        header = tk.Frame(self, bg=COLOR_HEADER, height=64)
        header.pack(fill="x", side="top")
        header_title = tk.Label(
            header, text="University Management Dashboard",
            font=(FONT_FAMILY, 17, "bold"), fg=COLOR_WHITE, bg=COLOR_HEADER,
            padx=22, pady=16
        )
        header_title.pack(side="left")

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=20, pady=20)

        self.tab_students = ttk.Frame(self.notebook)
        self.tab_hostels = ttk.Frame(self.notebook)
        self.tab_academics = ttk.Frame(self.notebook)
        self.tab_procedures = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_students, text="  Student Management  ")
        self.notebook.add(self.tab_hostels, text="  Hostel Occupancy  ")
        self.notebook.add(self.tab_academics, text="  Faculty & Courses  ")
        self.notebook.add(self.tab_procedures, text="  Views & Cursor Demo  ")

        self.build_students_tab()
        self.build_hostels_tab()
        self.build_academics_tab()
        self.build_procedures_tab()

    def configure_styles(self):
        self.style.configure(".", background=COLOR_BG, font=(FONT_FAMILY, 10))
        self.style.configure("TFrame", background=COLOR_BG)

        self.style.configure("TNotebook", background=COLOR_BG, borderwidth=0)
        self.style.configure(
            "TNotebook.Tab", font=(FONT_FAMILY, 10, "bold"),
            padding=[16, 9], background=COLOR_NEUTRAL, foreground=COLOR_TEXT_DARK
        )
        self.style.map(
            "TNotebook.Tab",
            background=[("selected", COLOR_PRIMARY)],
            foreground=[("selected", COLOR_WHITE)]
        )

        self.style.configure(
            "TLabelframe", background=COLOR_WHITE, borderwidth=1, relief="solid"
        )
        self.style.configure(
            "TLabelframe.Label", font=(FONT_FAMILY, 11, "bold"),
            foreground=COLOR_HEADER, background=COLOR_WHITE
        )

        self.style.configure(
            "Treeview", font=(FONT_FAMILY, 10), rowheight=29,
            background=COLOR_WHITE, fieldbackground=COLOR_WHITE, borderwidth=0
        )
        self.style.configure(
            "Treeview.Heading", font=(FONT_FAMILY, 10, "bold"),
            background=COLOR_HEADER, foreground=COLOR_WHITE, relief="flat"
        )
        self.style.map("Treeview.Heading", background=[("active", "#14304F")])
        self.style.map(
            "Treeview",
            background=[("selected", COLOR_PRIMARY)],
            foreground=[("selected", COLOR_WHITE)]
        )

        self.style.configure(
            "Primary.TButton", font=(FONT_FAMILY, 10, "bold"),
            background=COLOR_PRIMARY, foreground=COLOR_WHITE, borderwidth=0, padding=7
        )
        self.style.map("Primary.TButton", background=[("active", COLOR_PRIMARY_HOVER)])

        self.style.configure(
            "Danger.TButton", font=(FONT_FAMILY, 10, "bold"),
            background=COLOR_DANGER, foreground=COLOR_WHITE, borderwidth=0, padding=7
        )
        self.style.map("Danger.TButton", background=[("active", COLOR_DANGER_HOVER)])

        self.style.configure(
            "Action.TButton", font=(FONT_FAMILY, 10),
            background=COLOR_NEUTRAL, foreground=COLOR_TEXT_DARK, borderwidth=0, padding=7
        )
        self.style.map("Action.TButton", background=[("active", COLOR_NEUTRAL_HOVER)])

    def build_students_tab(self):
        card = ttk.LabelFrame(self.tab_students, text=" Register New Student ", padding=15)
        card.pack(fill="x", padx=10, pady=10)

        ttk.Label(card, text="First Name:").grid(row=0, column=0, padx=8, pady=8, sticky="w")
        self.ent_fn = ttk.Entry(card, width=15)
        self.ent_fn.grid(row=0, column=1, padx=8, pady=8)

        ttk.Label(card, text="Last Name:").grid(row=0, column=2, padx=8, pady=8, sticky="w")
        self.ent_ln = ttk.Entry(card, width=15)
        self.ent_ln.grid(row=0, column=3, padx=8, pady=8)

        ttk.Label(card, text="City:").grid(row=0, column=4, padx=8, pady=8, sticky="w")
        self.ent_city = ttk.Entry(card, width=15)
        self.ent_city.grid(row=0, column=5, padx=8, pady=8)

        ttk.Label(card, text="Hostel ID:").grid(row=1, column=0, padx=8, pady=8, sticky="w")
        self.ent_hostel = ttk.Entry(card, width=15)
        self.ent_hostel.grid(row=1, column=1, padx=8, pady=8)

        ttk.Label(card, text="Dept ID:").grid(row=1, column=2, padx=8, pady=8, sticky="w")
        self.ent_dept = ttk.Entry(card, width=15)
        self.ent_dept.grid(row=1, column=3, padx=8, pady=8)

        ttk.Button(
            card, text="Submit Registration", style="Primary.TButton",
            command=self.add_student
        ).grid(row=1, column=4, columnspan=2, padx=8, pady=8, sticky="e")

        action_bar = ttk.Frame(self.tab_students)
        action_bar.pack(fill="x", padx=10, pady=5)
        ttk.Button(
            action_bar, text="Refresh Records", style="Action.TButton",
            command=self.load_students
        ).pack(side="left", padx=5)
        ttk.Button(
            action_bar, text="Delete Selected", style="Danger.TButton",
            command=self.delete_student
        ).pack(side="right", padx=5)

        table_frame = ttk.Frame(self.tab_students)
        table_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.tree_std = ttk.Treeview(
            table_frame, columns=("ID", "Name", "City", "Hostel ID", "Dept ID"), show="headings"
        )
        for col in ("ID", "Name", "City", "Hostel ID", "Dept ID"):
            self.tree_std.heading(col, text=col)
            self.tree_std.column(col, width=180, anchor="center")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree_std.yview)
        self.tree_std.configure(yscroll=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tree_std.pack(fill="both", expand=True)

        self.load_students()

    def add_student(self):
        fn = self.ent_fn.get().strip()
        ln = self.ent_ln.get().strip()
        city = self.ent_city.get().strip()

        h_id = self.ent_hostel.get().strip()
        h_id = int(h_id) if h_id.isdigit() else None

        d_id = self.ent_dept.get().strip()
        d_id = int(d_id) if d_id.isdigit() else None

        if not fn:
            messagebox.showwarning("Input Validation Error", "First Name field is required!")
            return

        conn = get_connection()
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute(
                    """
                    INSERT INTO Student (F_Name, L_Name, City, Hostel_Id, D_Id, Dob)
                    VALUES (%s, %s, %s, %s, %s, '2003-05-15')
                    """,
                    (fn, ln, city, h_id, d_id)
                )
                conn.commit()
                messagebox.showinfo("Success", "Student Enrolled Successfully!")
                self.load_students()
                self.load_hostels()
            except mysql.connector.Error as e:
                messagebox.showerror("Constraint / Trigger Triggered", str(e.msg))
            finally:
                conn.close()

    def load_students(self):
        for row in self.tree_std.get_children():
            self.tree_std.delete(row)
        conn = get_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT Student_Id, CONCAT(F_Name, ' ', IFNULL(L_Name, '')), City,
                       IFNULL(Hostel_Id, 'Unassigned'), IFNULL(D_Id, 'Unassigned')
                FROM Student ORDER BY Student_Id DESC
                """
            )
            for idx, r in enumerate(cursor.fetchall(), start=1):
                tag = 'evenrow' if idx % 2 == 0 else 'oddrow'
                actual_id, rest = r[0], r[1:]
                self.tree_std.insert(
                    "", tk.END, iid=str(actual_id),
                    values=(idx,) + rest, tags=(tag,)
                )
            conn.close()

        self.tree_std.tag_configure('evenrow', background=COLOR_WHITE)
        self.tree_std.tag_configure('oddrow', background=COLOR_ROW_ALT)

    def delete_student(self):
        sel = self.tree_std.selection()
        if not sel:
            messagebox.showwarning("Selection Error", "Please select a row from the student table to delete.")
            return
        s_id = sel[0]  # iid = actual Student_Id, not the displayed S.No

        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete Student ID: {s_id}?"):
            conn = get_connection()
            if conn:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM Student WHERE Student_Id = %s", (s_id,))
                conn.commit()
                conn.close()
                messagebox.showinfo("Deleted", "Student Record Removed & Hostel Occupancy Decremented.")
                self.load_students()
                self.load_hostels()

    def build_hostels_tab(self):
        action_bar = ttk.Frame(self.tab_hostels)
        action_bar.pack(fill="x", padx=10, pady=10)
        ttk.Button(
            action_bar, text="Sync Live Hostel Occupancy", style="Action.TButton",
            command=self.load_hostels
        ).pack(side="left")

        table_frame = ttk.Frame(self.tab_hostels)
        table_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.tree_hst = ttk.Treeview(
            table_frame,
            columns=("Hostel ID", "Hostel Name", "Total Capacity", "Currently Occupied"),
            show="headings"
        )
        for col in ("Hostel ID", "Hostel Name", "Total Capacity", "Currently Occupied"):
            self.tree_hst.heading(col, text=col)
            self.tree_hst.column(col, width=220, anchor="center")

        self.tree_hst.pack(fill="both", expand=True)
        self.load_hostels()

    def load_hostels(self):
        for row in self.tree_hst.get_children():
            self.tree_hst.delete(row)
        conn = get_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT Hostel_Id, Hostel_Name, No_Of_Seats, Occupied_Seats FROM Hostel ORDER BY Hostel_Id"
            )
            for idx, r in enumerate(cursor.fetchall()):
                tag = 'evenrow' if idx % 2 == 0 else 'oddrow'
                self.tree_hst.insert("", tk.END, values=r, tags=(tag,))
            conn.close()

        self.tree_hst.tag_configure('evenrow', background=COLOR_WHITE)
        self.tree_hst.tag_configure('oddrow', background=COLOR_ROW_ALT)

    def build_academics_tab(self):
        action_bar = ttk.Frame(self.tab_academics)
        action_bar.pack(fill="x", padx=10, pady=10)
        ttk.Button(
            action_bar, text="Fetch Faculty Directory", style="Action.TButton",
            command=self.load_faculty
        ).pack(side="left")

        table_frame = ttk.Frame(self.tab_academics)
        table_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.tree_academics = ttk.Treeview(
            table_frame,
            columns=("Faculty ID", "Name", "Department", "Salary", "Contact Details"),
            show="headings"
        )
        for col in ("Faculty ID", "Name", "Department", "Salary", "Contact Details"):
            self.tree_academics.heading(col, text=col)
            self.tree_academics.column(col, width=200, anchor="center")

        self.tree_academics.pack(fill="both", expand=True)
        self.load_faculty()

    def load_faculty(self):
        for row in self.tree_academics.get_children():
            self.tree_academics.delete(row)
        conn = get_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT f.F_Id, f.Name, f.Department, CONCAT('\u20b9', f.Salary),
                       IFNULL(GROUP_CONCAT(fm.Mobile_No SEPARATOR ', '), 'N/A')
                FROM Faculty f
                LEFT JOIN Faculty_Mobile fm ON f.F_Id = fm.F_Id
                GROUP BY f.F_Id
                """
            )
            for idx, r in enumerate(cursor.fetchall()):
                tag = 'evenrow' if idx % 2 == 0 else 'oddrow'
                self.tree_academics.insert("", tk.END, values=r, tags=(tag,))
            conn.close()

        self.tree_academics.tag_configure('evenrow', background=COLOR_WHITE)
        self.tree_academics.tag_configure('oddrow', background=COLOR_ROW_ALT)

    def build_procedures_tab(self):
        card = ttk.LabelFrame(self.tab_procedures, text=" Run Views & Cursor Demo ", padding=15)
        card.pack(fill="x", padx=10, pady=10)

        ttk.Button(
            card, text="Run Department Student Audit (Cursor)", style="Primary.TButton",
            command=self.run_dept_audit
        ).pack(side="left", padx=10)
        ttk.Button(
            card, text="Run Hostel Occupancy View", style="Primary.TButton",
            command=self.run_hostel_report
        ).pack(side="left", padx=10)

        terminal_frame = ttk.LabelFrame(self.tab_procedures, text=" Console Output ", padding=10)
        terminal_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.txt_output = tk.Text(
            terminal_frame, font=("Consolas", 11), bg=COLOR_CONSOLE_BG,
            fg=COLOR_CONSOLE_TEXT, insertbackground=COLOR_WHITE, borderwidth=0
        )
        self.txt_output.pack(fill="both", expand=True)

    def run_dept_audit(self):
        self.txt_output.delete("1.0", tk.END)
        self.txt_output.insert(tk.END, "Executing Stored Procedure: DeptStudentAudit()...\n" + "-" * 50 + "\n")
        conn = get_connection()
        if conn:
            cursor = conn.cursor()
            try:
                cursor.callproc("DeptStudentAudit")
                for result in cursor.stored_results():
                    rows = result.fetchall()
                    for r in rows:
                        self.txt_output.insert(tk.END, f"> {r[0]}\n")
            except mysql.connector.Error as e:
                messagebox.showerror("Execution Error", str(e))
            finally:
                conn.close()

    def run_hostel_report(self):
        self.txt_output.delete("1.0", tk.END)
        self.txt_output.insert(tk.END, "Querying HostelOccupancyView...\n" + "-" * 50 + "\n")
        conn = get_connection()
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute(
                    "SELECT Hostel_Name, Occupied_Seats, No_Of_Seats, Vacant_Seats, Status FROM HostelOccupancyView"
                )
                for r in cursor.fetchall():
                    self.txt_output.insert(
                        tk.END,
                        f"> {r[0]} | {r[1]}/{r[2]} occupied | {r[3]} vacant | {r[4]}\n"
                    )
            except mysql.connector.Error as e:
                messagebox.showerror("Execution Error", str(e))
            finally:
                conn.close()


if __name__ == "__main__":
    app = ModernUniversityApp()
    app.mainloop()
