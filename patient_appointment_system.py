import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import os

# ====================== Classes ======================

class PatientProfile:
    def __init__(self, full_name, birth_date, contact_number):
        self.full_name = full_name
        self.birth_date = birth_date
        self.contact_number = contact_number


class MedicalAppointment:
    def __init__(self, patient, date, time, status, appt_id):
        self.patient = patient
        self.date = date
        self.time = time
        self.status = status
        self.id = appt_id


class AppointmentManager:
    def __init__(self):
        self.appointments = []

    def add_appointment(self, appointment):
        self.appointments.append(appointment)

    def delete_appointment(self, appt_id):
        for appt in self.appointments:
            if appt.id == appt_id:
                self.appointments.remove(appt)
                return True
        return False

    def get_appointment(self, appt_id):
        for appt in self.appointments:
            if appt.id == appt_id:
                return appt
        return None

    def conflicts(self, date, time):
        return any(appt.date == date and appt.time == time for appt in self.appointments)


manager = AppointmentManager()
appointment_id_counter = 1


# ====================== Functions ======================

def schedule_appointment():
    global appointment_id_counter

    name = entry_name.get()
    birth = entry_birth.get()
    phone = entry_phone.get()
    date = entry_date.get()
    time = entry_time.get()

    if not name or not birth or not phone or not date or not time:
        messagebox.showerror("Error", "All fields are required.")
        return

    if manager.conflicts(date, time):
        messagebox.showerror("Error", "Conflict! Another appointment exists at same date & time")
        return

    patient = PatientProfile(name, birth, phone)
    appt = MedicalAppointment(patient, date, time, "Scheduled", appointment_id_counter)

    manager.add_appointment(appt)

    tree.insert("", "end", values=(appt.id, name, date, time, "Scheduled"))

    appointment_id_counter += 1
    messagebox.showinfo("Success", "Appointment Added Successfully")


def delete_appointment():
    selected = tree.selection()
    if not selected:
        messagebox.showerror("Error", "Select an appointment to delete")
        return

    appt_id = int(tree.item(selected[0])["values"][0])

    if manager.delete_appointment(appt_id):
        tree.delete(selected[0])
        messagebox.showinfo("Deleted", "Appointment Deleted Successfully")
    else:
        messagebox.showerror("Error", "Appointment Not Found")


def update_appointment():
    selected = tree.selection()
    if not selected:
        messagebox.showerror("Error", "Select an appointment to update")
        return

    appt_id = int(tree.item(selected[0])["values"][0])
    appt = manager.get_appointment(appt_id)

    if not appt:
        messagebox.showerror("Error", "Appointment not found")
        return

    appt.patient.full_name = entry_name.get() or appt.patient.full_name
    appt.patient.birth_date = entry_birth.get() or appt.patient.birth_date
    appt.patient.contact_number = entry_phone.get() or appt.patient.contact_number
    appt.date = entry_date.get() or appt.date
    appt.time = entry_time.get() or appt.time

    tree.item(selected[0], values=(appt.id, appt.patient.full_name, appt.date, appt.time, appt.status))

    messagebox.showinfo("Updated", "Appointment Updated Successfully")


# ====================== GUI ======================

root = tk.Tk()
root.title("Medical Appointment System")
root.geometry("900x600")
root.configure(bg="#1f2937")   # dark background

# ====================== Logos Section ======================
try:
    # Get current script directory
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    # ===== اسماء الصور هنا =====
    uni_path = os.path.join(BASE_DIR, "20231125142217!ASU_Jordan_logo.png")
    college_path = os.path.join(BASE_DIR, "images.png")

    # Load images
    uni_logo = tk.PhotoImage(file=uni_path)
    college_logo = tk.PhotoImage(file=college_path)

    # Resize logos to fixed width/height
    def resize_image(img, max_width=200, max_height=200):
        w_ratio = max(img.width() // max_width, 1)
        h_ratio = max(img.height() // max_height, 1)
        return img.subsample(w_ratio, h_ratio)

    root.uni_logo = resize_image(uni_logo)
    root.college_logo = resize_image(college_logo)

    top_frame = tk.Frame(root, bg="#1f2937")
    top_frame.pack(fill="x", pady=5)

    uni_label = tk.Label(top_frame, image=root.uni_logo, bg="#1f2937")
    uni_label.pack(side="left", padx=30)

    college_label = tk.Label(top_frame, image=root.college_logo, bg="#1f2937")
    college_label.pack(side="right", padx=30)

except Exception as e:
    print("Image Load Error:", e)

# ======= Title =======
title = tk.Label(
    root,
    text="Medical Appointment System",
    font=("Arial", 22, "bold"),
    fg="white",
    bg="#1f2937"
)
title.pack(pady=5)

subtitle = tk.Label(
    root,
    text="Created with love by Raghad & Fatima 💙",
    font=("Arial", 12, "italic"),
    fg="#93c5fd",
    bg="#1f2937"
)
subtitle.pack(pady=3)

# ======= Input Frame =======
frame = tk.Frame(root, bg="#111827", padx=15, pady=15)
frame.pack(pady=10)

label_style = {"fg": "white", "bg": "#111827", "font": ("Arial", 11)}

tk.Label(frame, text="Full Name", **label_style).grid(row=0, column=0, sticky="w")
entry_name = tk.Entry(frame, width=30)
entry_name.grid(row=0, column=1, padx=10, pady=5)

tk.Label(frame, text="Birth Date (YYYY-MM-DD)", **label_style).grid(row=1, column=0, sticky="w")
entry_birth = tk.Entry(frame, width=30)
entry_birth.grid(row=1, column=1, padx=10, pady=5)

tk.Label(frame, text="Contact Number", **label_style).grid(row=2, column=0, sticky="w")
entry_phone = tk.Entry(frame, width=30)
entry_phone.grid(row=2, column=1, padx=10, pady=5)

tk.Label(frame, text="Appointment Date", **label_style).grid(row=3, column=0, sticky="w")
entry_date = tk.Entry(frame, width=30)
entry_date.grid(row=3, column=1, padx=10, pady=5)

tk.Label(frame, text="Appointment Time", **label_style).grid(row=4, column=0, sticky="w")
entry_time = tk.Entry(frame, width=30)
entry_time.grid(row=4, column=1, padx=10, pady=5)

# ======= Buttons =======
btn_frame = tk.Frame(root, bg="#1f2937")
btn_frame.pack(pady=10)

def styled_button(text, cmd):
    return tk.Button(
        btn_frame,
        text=text,
        command=cmd,
        width=18,
        height=1,
        bg="#2563eb",
        fg="white",
        activebackground="#3b82f6",
        font=("Arial", 11, "bold"),
        relief="ridge",
        bd=2
    )

styled_button("Add Appointment", schedule_appointment).grid(row=0, column=0, padx=8)
styled_button("Update Appointment", update_appointment).grid(row=0, column=1, padx=8)
styled_button("Delete Appointment", delete_appointment).grid(row=0, column=2, padx=8)

# ======= Table =======
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background="#e5e7eb",
    foreground="black",
    rowheight=28,
    fieldbackground="#e5e7eb"
)

style.map("Treeview", background=[("selected", "#60a5fa")])

columns = ("ID", "Name", "Date", "Time", "Status")
tree = ttk.Treeview(root, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=120)

tree.pack(expand=True, fill="both", pady=10)

root.mainloop()
