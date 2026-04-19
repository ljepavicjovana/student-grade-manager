import csv
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, ttk

import customtkinter as ctk


class StudentGradeManager(ctk.CTk):
    def __init__(self) -> None:
        super().__init__()

        self.title("Student Grade Manager")
        self.geometry("1020x680")
        self.minsize(920, 620)

        ctk.set_appearance_mode("System")
        ctk.set_default_color_theme("blue")
        self.configure(fg_color="#f3f6fb")

        self.csv_file = Path(__file__).with_name("student_grades.csv")
        self.selected_record_id = None

        self.student_var = tk.StringVar()
        self.subject_var = tk.StringVar()
        self.grade_var = tk.StringVar()
        self.average_var = tk.StringVar(value="Prosjek: N/A")
        self.status_var = tk.StringVar(value="Unesite podatke za novi zapis.")

        self.ensure_csv_exists()
        self.setup_table_style()
        self.configure_grid()
        self.create_widgets()
        self.load_data()

    def configure_grid(self) -> None:
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(5, weight=1)

    def setup_table_style(self) -> None:
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background="#ffffff",
            fieldbackground="#ffffff",
            foreground="#243447",
            rowheight=34,
            borderwidth=0,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Treeview.Heading",
            background="#16324f",
            foreground="#ffffff",
            font=("Segoe UI Semibold", 10),
            relief="flat",
            padding=(8, 10),
        )
        style.map(
            "Treeview",
            background=[("selected", "#dbeafe")],
            foreground=[("selected", "#10233b")],
        )
        style.map(
            "Treeview.Heading",
            background=[("active", "#1d456d")],
        )

    def create_widgets(self) -> None:
        header_frame = ctk.CTkFrame(
            self,
            corner_radius=18,
            fg_color="#16324f",
        )
        header_frame.grid(row=0, column=0, padx=20, pady=(20, 14), sticky="ew")
        header_frame.grid_columnconfigure(0, weight=1)

        title_label = ctk.CTkLabel(
            header_frame,
            text="Student Grade Manager",
            text_color="#f8fbff",
            font=ctk.CTkFont(size=28, weight="bold"),
        )
        title_label.grid(row=0, column=0, padx=22, pady=(18, 4), sticky="w")

        subtitle_label = ctk.CTkLabel(
            header_frame,
            text="Evidencija ocjena sa pregledom, izmjenama i prosjekom.",
            text_color="#d3dfeb",
            font=ctk.CTkFont(size=13),
        )
        subtitle_label.grid(row=1, column=0, padx=22, pady=(0, 18), sticky="w")

        form_frame = ctk.CTkFrame(self, corner_radius=18, fg_color="#ffffff")
        form_frame.grid(row=1, column=0, padx=20, pady=(0, 12), sticky="ew")
        form_frame.grid_columnconfigure(1, weight=1)
        form_frame.grid_columnconfigure(3, weight=1)

        form_title = ctk.CTkLabel(
            form_frame,
            text="Unos i izmjene",
            text_color="#16324f",
            font=ctk.CTkFont(size=18, weight="bold"),
        )
        form_title.grid(row=0, column=0, columnspan=4, padx=16, pady=(16, 6), sticky="w")

        student_label = ctk.CTkLabel(form_frame, text="Ime i prezime studenta")
        student_label.grid(row=1, column=0, padx=(16, 10), pady=(10, 10), sticky="w")

        self.student_entry = ctk.CTkEntry(
            form_frame,
            textvariable=self.student_var,
            height=38,
            corner_radius=12,
            border_width=1,
            border_color="#c7d4e2",
            fg_color="#f9fbfd",
        )
        self.student_entry.grid(row=1, column=1, padx=(0, 15), pady=(10, 10), sticky="ew")

        subject_label = ctk.CTkLabel(form_frame, text="Predmet")
        subject_label.grid(row=1, column=2, padx=(0, 10), pady=(10, 10), sticky="w")

        self.subject_entry = ctk.CTkEntry(
            form_frame,
            textvariable=self.subject_var,
            height=38,
            corner_radius=12,
            border_width=1,
            border_color="#c7d4e2",
            fg_color="#f9fbfd",
        )
        self.subject_entry.grid(row=1, column=3, padx=(0, 15), pady=(10, 10), sticky="ew")

        grade_label = ctk.CTkLabel(form_frame, text="Ocjena")
        grade_label.grid(row=2, column=0, padx=(16, 10), pady=(0, 16), sticky="w")

        self.grade_entry = ctk.CTkEntry(
            form_frame,
            textvariable=self.grade_var,
            height=38,
            corner_radius=12,
            border_width=1,
            border_color="#c7d4e2",
            fg_color="#f9fbfd",
        )
        self.grade_entry.grid(row=2, column=1, padx=(0, 15), pady=(0, 16), sticky="ew")

        hint_label = ctk.CTkLabel(
            form_frame,
            text="Dozvoljene vrijednosti: cijeli brojevi od 6 do 10",
            text_color="#5f7288",
            font=ctk.CTkFont(size=12),
        )
        hint_label.grid(row=2, column=2, columnspan=2, padx=(0, 15), pady=(0, 16), sticky="w")

        button_frame = ctk.CTkFrame(self, fg_color="transparent")
        button_frame.grid(row=2, column=0, padx=20, pady=(0, 12), sticky="ew")
        for column in range(4):
            button_frame.grid_columnconfigure(column, weight=1)

        add_button = ctk.CTkButton(
            button_frame,
            text="Dodaj",
            command=self.add_record,
            height=40,
            corner_radius=12,
            fg_color="#1f9d55",
            hover_color="#18864a",
        )
        add_button.grid(row=0, column=0, padx=5, pady=5, sticky="ew")

        update_button = ctk.CTkButton(
            button_frame,
            text="Azuriraj",
            command=self.update_record,
            height=40,
            corner_radius=12,
            fg_color="#2563eb",
            hover_color="#1d4ed8",
        )
        update_button.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        delete_button = ctk.CTkButton(
            button_frame,
            text="Obrisi",
            command=self.delete_record,
            height=40,
            corner_radius=12,
            fg_color="#dc2626",
            hover_color="#b91c1c",
        )
        delete_button.grid(row=0, column=2, padx=5, pady=5, sticky="ew")

        clear_button = ctk.CTkButton(
            button_frame,
            text="Ocisti",
            command=self.clear_form,
            height=40,
            corner_radius=12,
            fg_color="#64748b",
            hover_color="#475569",
        )
        clear_button.grid(row=0, column=3, padx=5, pady=5, sticky="ew")

        table_frame = ctk.CTkFrame(self, corner_radius=18, fg_color="#ffffff")
        table_frame.grid(row=5, column=0, padx=20, pady=10, sticky="nsew")
        table_frame.grid_columnconfigure(0, weight=1)
        table_frame.grid_rowconfigure(1, weight=1)

        table_title = ctk.CTkLabel(
            table_frame,
            text="Svi zapisi",
            text_color="#16324f",
            font=ctk.CTkFont(size=18, weight="bold"),
        )
        table_title.grid(row=0, column=0, padx=16, pady=(16, 10), sticky="w")

        columns = ("id", "student_name", "subject", "grade")
        self.table = ttk.Treeview(table_frame, columns=columns, show="headings", height=14)
        self.table.heading("id", text="ID")
        self.table.heading("student_name", text="Student")
        self.table.heading("subject", text="Predmet")
        self.table.heading("grade", text="Ocjena")

        self.table.column("id", width=70, anchor="center", stretch=False)
        self.table.column("student_name", width=260, anchor="w")
        self.table.column("subject", width=260, anchor="w")
        self.table.column("grade", width=100, anchor="center", stretch=False)

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)

        self.table.grid(row=1, column=0, padx=(16, 0), pady=(0, 16), sticky="nsew")
        scrollbar.grid(row=1, column=1, padx=(0, 16), pady=(0, 16), sticky="ns")
        self.table.bind("<<TreeviewSelect>>", self.on_row_select)

        footer_frame = ctk.CTkFrame(self, corner_radius=18, fg_color="#ffffff")
        footer_frame.grid(row=6, column=0, padx=20, pady=(0, 20), sticky="ew")
        footer_frame.grid_columnconfigure(0, weight=1)
        footer_frame.grid_columnconfigure(1, weight=1)

        average_label = ctk.CTkLabel(
            footer_frame,
            textvariable=self.average_var,
            text_color="#16324f",
            font=ctk.CTkFont(size=18, weight="bold"),
        )
        average_label.grid(row=0, column=0, padx=15, pady=15, sticky="w")

        status_label = ctk.CTkLabel(
            footer_frame,
            textvariable=self.status_var,
            text_color="#4f6479",
            anchor="e",
            justify="right",
        )
        status_label.grid(row=0, column=1, padx=15, pady=15, sticky="e")

    def ensure_csv_exists(self) -> None:
        if self.csv_file.exists():
            return

        with self.csv_file.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["id", "student_name", "subject", "grade"])

    def read_records(self) -> list[dict[str, str]]:
        with self.csv_file.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)

    def write_records(self, records: list[dict[str, str]]) -> None:
        with self.csv_file.open("w", newline="", encoding="utf-8") as file:
            fieldnames = ["id", "student_name", "subject", "grade"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(records)

    def get_next_id(self, records: list[dict[str, str]]) -> int:
        if not records:
            return 1
        return max(int(record["id"]) for record in records) + 1

    def validate_inputs(self) -> tuple[str, str, int] | None:
        student_name = self.student_var.get().strip()
        subject = self.subject_var.get().strip()
        grade_text = self.grade_var.get().strip()

        if not student_name:
            self.status_var.set("Ime studenta je obavezno.")
            messagebox.showerror("Greska", "Unesite ime studenta.")
            return None

        if not subject:
            self.status_var.set("Predmet je obavezan.")
            messagebox.showerror("Greska", "Unesite naziv predmeta.")
            return None

        if not grade_text:
            self.status_var.set("Ocjena je obavezna.")
            messagebox.showerror("Greska", "Unesite ocjenu.")
            return None

        try:
            grade = int(grade_text)
        except ValueError:
            self.status_var.set("Ocjena mora biti cijeli broj.")
            messagebox.showerror("Greska", "Ocjena mora biti cijeli broj.")
            return None

        if not 6 <= grade <= 10:
            self.status_var.set("Ocjena mora biti izmedju 6 i 10.")
            messagebox.showerror("Greska", "Ocjena mora biti izmedju 6 i 10.")
            return None

        return student_name, subject, grade

    def add_record(self) -> None:
        validated_data = self.validate_inputs()
        if validated_data is None:
            return

        student_name, subject, grade = validated_data
        records = self.read_records()
        new_record = {
            "id": str(self.get_next_id(records)),
            "student_name": student_name,
            "subject": subject,
            "grade": str(grade),
        }
        records.append(new_record)
        self.write_records(records)

        self.load_data()
        self.clear_form()
        self.status_var.set("Zapis je uspjesno dodat.")

    def update_record(self) -> None:
        if self.selected_record_id is None:
            self.status_var.set("Odaberite zapis koji zelite azurirati.")
            messagebox.showwarning("Upozorenje", "Prvo odaberite zapis iz tabele.")
            return

        validated_data = self.validate_inputs()
        if validated_data is None:
            return

        student_name, subject, grade = validated_data
        records = self.read_records()
        updated = False

        for record in records:
            if record["id"] == str(self.selected_record_id):
                record["student_name"] = student_name
                record["subject"] = subject
                record["grade"] = str(grade)
                updated = True
                break

        if not updated:
            self.status_var.set("Odabrani zapis nije pronadjen.")
            messagebox.showerror("Greska", "Zapis za azuriranje nije pronadjen.")
            return

        self.write_records(records)
        self.load_data()
        self.clear_form()
        self.status_var.set("Zapis je uspjesno azuriran.")

    def delete_record(self) -> None:
        if self.selected_record_id is None:
            self.status_var.set("Odaberite zapis koji zelite obrisati.")
            messagebox.showwarning("Upozorenje", "Prvo odaberite zapis iz tabele.")
            return

        confirm = messagebox.askyesno(
            "Potvrda brisanja",
            "Da li ste sigurni da zelite obrisati odabrani zapis?",
        )
        if not confirm:
            self.status_var.set("Brisanje je otkazano.")
            return

        records = self.read_records()
        filtered_records = [
            record for record in records if record["id"] != str(self.selected_record_id)
        ]

        if len(filtered_records) == len(records):
            self.status_var.set("Odabrani zapis nije pronadjen.")
            messagebox.showerror("Greska", "Zapis za brisanje nije pronadjen.")
            return

        self.write_records(filtered_records)
        self.load_data()
        self.clear_form()
        self.status_var.set("Zapis je uspjesno obrisan.")

    def load_data(self) -> None:
        for item in self.table.get_children():
            self.table.delete(item)

        records = self.read_records()
        for record in records:
            self.table.insert(
                "",
                "end",
                values=(
                    record["id"],
                    record["student_name"],
                    record["subject"],
                    record["grade"],
                ),
            )

        self.calculate_average(records)

    def calculate_average(self, records: list[dict[str, str]] | None = None) -> float:
        if records is None:
            records = self.read_records()

        if not records:
            self.average_var.set("Prosjek: N/A")
            return 0.0

        grades = [int(record["grade"]) for record in records]
        average = sum(grades) / len(grades)
        self.average_var.set(f"Prosjek: {average:.2f}")
        return average

    def on_row_select(self, _event: tk.Event) -> None:
        selection = self.table.selection()
        if not selection:
            return

        values = self.table.item(selection[0], "values")
        self.selected_record_id = values[0]
        self.student_var.set(values[1])
        self.subject_var.set(values[2])
        self.grade_var.set(values[3])
        self.status_var.set(f"Odabran je zapis ID {self.selected_record_id}.")

    def clear_form(self) -> None:
        self.student_var.set("")
        self.subject_var.set("")
        self.grade_var.set("")
        self.selected_record_id = None
        self.table.selection_remove(self.table.selection())
        self.student_entry.focus()
        if not self.table.selection():
            self.status_var.set("Unesite podatke za novi zapis.")


if __name__ == "__main__":
    app = StudentGradeManager()
    app.mainloop()
