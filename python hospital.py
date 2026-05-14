import tkinter as tk
from tkinter import messagebox, ttk
import mysql.connector

# Database connection
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="0106",
        database="hospital"
    )

def clear_frame():
    for widget in root.winfo_children():
        widget.destroy()

class LoginApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Login System")
        self.root.geometry("800x600")
        self.root.configure(bg='#e6f2ff')
        self.create_login_page()
        
    def clear_widgets(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def create_login_page(self):
        self.clear_widgets()
        frame = tk.Frame(self.root, bg='white', bd=5)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        tk.Label(frame, text="Username", font=("Arial", 12)).grid(row=0, column=0, pady=10, padx=10)
        self.username_entry = tk.Entry(frame)
        self.username_entry.grid(row=0, column=1, pady=10)

        tk.Label(frame, text="Role", font=("Arial", 12)).grid(row=1, column=0, pady=10, padx=10)
        self.role_combo = ttk.Combobox(frame, values=["Patients", "Doctors", "Employees"], state="readonly")
        self.role_combo.grid(row=1, column=1, pady=10)

        tk.Label(frame, text="Password", font=("Arial", 12)).grid(row=2, column=0, pady=10, padx=10)
        self.password_entry = tk.Entry(frame, show="*")
        self.password_entry.grid(row=2, column=1, pady=10)

        tk.Button(frame, text="Login", command=self.login_user).grid(row=3, columnspan=2, pady=20)

        forgot_label = tk.Label(frame, text="Forgot Password?", fg="blue", cursor="hand2")
        forgot_label.grid(row=4, columnspan=2)
        forgot_label.bind("<Button-1>", lambda e: self.create_forgot_password_page())

        signup_label = tk.Label(frame, text="New User? Sign up", fg="blue", cursor="hand2")
        signup_label.grid(row=5, columnspan=2)
        signup_label.bind("<Button-1>", lambda e: self.create_signup_page())

    def create_signup_page(self):
        self.clear_widgets()
        frame = tk.Frame(self.root, bg='white', bd=5)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        tk.Label(frame, text="New Username", font=("Arial", 12)).grid(row=0, column=0, pady=10)
        new_username = tk.Entry(frame)
        new_username.grid(row=0, column=1, pady=10)

        tk.Label(frame, text="Role", font=("Arial", 12)).grid(row=1, column=0, pady=10)
        role_combo = ttk.Combobox(frame, values=["Patients", "Doctors", "Employees"], state="readonly")
        role_combo.grid(row=1, column=1, pady=10)

        tk.Label(frame, text="ID", font=("Arial", 12)).grid(row=2, column=0, pady=10)
        id_entry = tk.Entry(frame)
        id_entry.grid(row=2, column=1, pady=10)

        tk.Label(frame, text="Password", font=("Arial", 12)).grid(row=3, column=0, pady=10)
        password = tk.Entry(frame, show="*")
        password.grid(row=3, column=1, pady=10)

        tk.Label(frame, text="Confirm Password", font=("Arial", 12)).grid(row=4, column=0, pady=10)
        confirm_password = tk.Entry(frame, show="*")
        confirm_password.grid(row=4, column=1, pady=10)

        def register_user():
            username = new_username.get()
            role = role_combo.get()
            entered_id = id_entry.get()
            pwd = password.get()
            confirm_pwd = confirm_password.get()

            if pwd != confirm_pwd:
                messagebox.showerror("Error", "Passwords do not match")
                return

            conn = get_db_connection()
            cursor = conn.cursor()

            cursor.execute("SELECT username FROM users WHERE username = %s", (username,))
            if cursor.fetchone():
                messagebox.showerror("Error", "Username already exists")
                conn.close()
                return

            valid = False
            if role == "Patients":
                cursor.execute("SELECT patient_id FROM patients WHERE patient_id = %s", (entered_id,))
                valid = cursor.fetchone()
            elif role == "Doctors":
                cursor.execute("SELECT doctor_id FROM doctors WHERE doctor_id = %s", (entered_id,))
                valid = cursor.fetchone()
            elif role == "Employees":
                cursor.execute("SELECT employee_id FROM employees WHERE employee_id = %s", (entered_id,))
                valid = cursor.fetchone()

            if not valid:
                messagebox.showerror("Error", "Invalid ID for selected role")
                conn.close()
                return

            try:
                cursor.execute("""
                    INSERT INTO users (username, password_hash, role, patient_id, doctor_id, employee_id)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """, (
                    username, pwd, role,
                    entered_id if role == "Patients" else None,
                    entered_id if role == "Doctors" else None,
                    entered_id if role == "Employees" else None
                ))
                conn.commit()
                messagebox.showinfo("Success", "Registration successful")
                self.create_login_page()
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", f"An error occurred:\n{err}")
            finally:
                conn.close()

        tk.Button(frame, text="Sign Up", command=register_user).grid(row=5, columnspan=2, pady=20)

    def create_forgot_password_page(self):
        self.clear_widgets()
        frame = tk.Frame(self.root, bg='white', bd=5)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        self.logout_button = tk.Button(self.root, text="Logout", command=self.logout, width=10)
        self.logout_button.place(x=10, y=10)

        tk.Label(frame, text="Username", font=("Arial", 12)).grid(row=0, column=0, pady=10)
        username = tk.Entry(frame)
        username.grid(row=0, column=1, pady=10)

        tk.Label(frame, text="Role", font=("Arial", 12)).grid(row=1, column=0, pady=10)
        role_combo = ttk.Combobox(frame, values=["Patients", "Doctors", "Employees"], state="readonly")
        role_combo.grid(row=1, column=1, pady=10)

        tk.Label(frame, text="New Password", font=("Arial", 12)).grid(row=2, column=0, pady=10)
        new_password = tk.Entry(frame, show="*")
        new_password.grid(row=2, column=1, pady=10)

        tk.Label(frame, text="Confirm Password", font=("Arial", 12)).grid(row=3, column=0, pady=10)
        confirm_password = tk.Entry(frame, show="*")
        confirm_password.grid(row=3, column=1, pady=10)

        def update_password():
            user = username.get()
            role = role_combo.get()
            pwd = new_password.get()
            confirm_pwd = confirm_password.get()

            if pwd != confirm_pwd:
                messagebox.showerror("Error", "Passwords do not match")
                return

            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE username = %s AND role = %s", (user, role))
            if cursor.fetchone():
                cursor.execute("UPDATE users SET password_hash = %s WHERE username = %s AND role = %s", (pwd, user, role))
                conn.commit()
                messagebox.showinfo("Success", "Password updated")
                self.create_login_page()
            else:
                messagebox.showerror("Error", "User not found")
            conn.close()

        tk.Button(frame, text="Reset Password", command=update_password).grid(row=4, columnspan=2, pady=20)

    def login_user(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        role = self.role_combo.get()

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE username = %s AND role = %s", (username, role))
        user = cursor.fetchone()

        if not user:
            messagebox.showerror("Error", "User does not exist. Try to sign up.")
        elif user["password_hash"] != password:
            messagebox.showerror("Error", "Incorrect password")
        else:
            if role == "Patients":
                self.show_patient_dashboard(user["patient_id"])
            elif role == "Doctors":
                self.show_doctor_dashboard(user["doctor_id"])
            elif role == "Employees":
                self.show_employee_dashboard(user["employee_id"])

        conn.close()


    def logout(self):
        """Function to handle logout and return to the login screen"""
        self.clear_widgets()
        self.create_login_page()


    def show_patient_dashboard(self, patient_id):
        self.clear_widgets()
        self.logout_button = tk.Button(self.root, text="Logout", command=self.logout, width=10)
        self.logout_button.place(x=10, y=10)

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT first_name, last_name, date_of_birth, gender, address, contact_number 
            FROM patients WHERE patient_id = %s
        """, (patient_id,))
        patient = cursor.fetchone()

        if not patient:
            tk.Label(self.root, text="Patient not found!", font=("Arial", 16), fg="red").pack(pady=20)
            return

        first_name, last_name, dob, gender, address, phone = patient
        full_name = f"{first_name} {last_name}"

        # Welcome label
        tk.Label(self.root, text=f"Welcome {full_name} (ID: {patient_id})", font=("Arial", 16), bg="#e6f2ff").pack(pady=10)

        # ➕ Patient details section (added below welcome)
        details_frame = tk.Frame(self.root, bg="#e6f2ff")
        details_frame.pack(pady=5)

        tk.Label(details_frame, text=f"DOB: {dob}", font=("Arial", 12), bg="#e6f2ff", anchor="w").pack(fill="x")
        tk.Label(details_frame, text=f"Gender: {gender}", font=("Arial", 12), bg="#e6f2ff", anchor="w").pack(fill="x")
        tk.Label(details_frame, text=f"Address: {address}", font=("Arial", 12), bg="#e6f2ff", anchor="w").pack(fill="x")
        tk.Label(details_frame, text=f"Phone: {phone}", font=("Arial", 12), bg="#e6f2ff", anchor="w").pack(fill="x")

        # Prescription list
        self.prescription_listbox = tk.Listbox(self.root, width=40, height=10)
        self.prescription_listbox.pack(pady=10)

        self.detail_label = tk.Label(self.root, text="Prescription Details will appear here", bg="#e6f2ff", justify="left")
        self.detail_label.pack(pady=10)

        self.prescription_id_map = {}

        cursor.execute("SELECT prescription_id, prescription_date FROM prescriptions WHERE patient_id = %s", (patient_id,))
        prescriptions = cursor.fetchall()
        for idx, (pid, date) in enumerate(prescriptions):
            self.prescription_listbox.insert(tk.END, date)
            self.prescription_id_map[idx] = pid

        self.prescription_listbox.bind("<<ListboxSelect>>", self.show_prescription_details)

        cursor.close()
        conn.close()

    def show_prescription_details(self, event):
        selection = self.prescription_listbox.curselection()
        if not selection:
            return

        pres_id = self.prescription_id_map[selection[0]]

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT p.prescription_date, p.notes, d.first_name, d.last_name
            FROM prescriptions p
            JOIN doctors d ON p.doctor_id = d.doctor_id
            WHERE p.prescription_id = %s
        """, (pres_id,))
        pres_data = cursor.fetchone()

        cursor.execute("""
            SELECT m.name, pm.quantity, pm.dosage
            FROM prescription_medicines pm
            JOIN medicines m ON pm.medicine_id = m.medicine_id
            WHERE pm.prescription_id = %s
        """, (pres_id,))
        meds = cursor.fetchall()

        conn.close()

        if pres_data:
            date, notes, doc_fname, doc_lname = pres_data
            detail_text = f"Doctor: Dr. {doc_fname} {doc_lname}\nDate: {date}\nPrescription ID: {pres_id}\nNotes: {notes}\n\nMedicines:\n"
            for med_name, qty, dosage in meds:
                detail_text += f"- {med_name}: {qty} unit(s), {dosage}\n"
            self.detail_label.config(text=detail_text)

    def show_doctor_dashboard(self, doctor_id):
        self.clear_widgets()
        self.logout_button = tk.Button(self.root, text="Logout", command=self.logout, width=10)
        self.logout_button.place(x=10, y=10)
        self.prescribe_button = tk.Button(self.root, text="Prescribe", command=lambda: self.prescribe_medicine(doctor_id), width=12, bg="lightgreen")
        self.prescribe_button.place(x=120, y=10)


        conn = get_db_connection()
        cursor = conn.cursor()

        # Fetch full doctor details
        cursor.execute("SELECT first_name, last_name, specialization, contact_number, email, created_at FROM doctors WHERE doctor_id = %s", (doctor_id,))
        doctor = cursor.fetchone()
        full_name = f"Dr. {doctor[0]} {doctor[1]}"

        # Welcome Label
        tk.Label(self.root, text=f"Welcome {full_name} (ID: {doctor_id})", font=("Arial", 16), bg="#e6f2ff").pack(pady=20)

        # Doctor Details Display (just below welcome)
        doctor_details = f"Specialization: {doctor[2]}\nContact Number: {doctor[3]}\nEmail: {doctor[4]}\nJoined On: {doctor[5]}"
        tk.Label(self.root, text=doctor_details, font=("Arial", 12), bg="white", bd=2, relief="groove", justify="left", anchor="w", padx=10, pady=5, width=60).pack(pady=10)

        # Prescription Listbox
        self.prescription_listbox = tk.Listbox(self.root, width=40, height=10)
        self.prescription_listbox.pack(pady=10)

        # Details area for selected prescription
        self.detail_label = tk.Label(self.root, text="Prescription Details will appear here", bg="#e6f2ff", justify="left")
        self.detail_label.pack(pady=10)

        # Populate prescriptions
        self.prescription_id_map = {}
        cursor.execute("SELECT prescription_id, prescription_date FROM prescriptions WHERE doctor_id = %s", (doctor_id,))
        prescriptions = cursor.fetchall()
        for idx, (pid, date) in enumerate(prescriptions):
            self.prescription_listbox.insert(tk.END, date)
            self.prescription_id_map[idx] = pid

        self.prescription_listbox.bind("<<ListboxSelect>>", self.show_doctor_prescription_details)
        conn.close()
    
    def show_employee_dashboard(self, employee_id):
        self.clear_widgets()
        self.logout_button = tk.Button(self.root, text="Logout", command=self.logout, width=10)
        self.logout_button.place(x=10, y=10)

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT first_name, last_name, role, contact_number, email, salary, hire_date
            FROM employees WHERE employee_id = %s
        """, (employee_id,))
        employee = cursor.fetchone()
        conn.close()

        if not employee:
            messagebox.showerror("Error", "Employee not found.")
            return

        full_name = f"{employee[0]} {employee[1]}"
        tk.Label(self.root, text=f"Welcome {full_name} (ID: {employee_id})", font=("Arial", 16), bg="#e6f2ff").pack(pady=20)

        # === Employee Details Frame ===
        details_frame = tk.Frame(self.root, bg="#e6f2ff")
        details_frame.pack(pady=10)

        labels = ["First Name", "Last Name", "Role", "Contact Number", "Email", "Salary", "Hire Date"]
        for i, label in enumerate(labels):
            tk.Label(details_frame, text=label + ":", font=("Arial", 12, "bold"), bg="#e6f2ff").grid(row=i, column=0, sticky="w", padx=10, pady=3)
            value_label = tk.Label(details_frame, text=str(employee[i]), font=("Arial", 12), bg="white", anchor="w", width=30, relief="sunken")
            value_label.grid(row=i, column=1, sticky="w", padx=10, pady=3)

        # === Dashboard Buttons ===
        btn_frame = tk.Frame(self.root, bg="#e6f2ff")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="View Medicine Stock", width=25, command=self.view_medicine_stock).grid(row=0, column=0, padx=10, pady=10)
        tk.Button(btn_frame, text="Generate Bill", width=25, command=self.generate_bill_page).grid(row=0, column=1, padx=10, pady=10)
        tk.Button(btn_frame, text="View All Bills", width=25, command=lambda: self.view_bills_page(employee_id)).grid(row=0, column=2, padx=10, pady=10)
        tk.Button(btn_frame, text="Add New Patient", width=25, command=self.add_patient_page).grid(row=1, column=0, padx=10, pady=10)
        tk.Button(btn_frame, text="Edit Patient Details", width=25, command=lambda: self.edit_patient_details(employee_id)).grid(row=1, column=1, padx=10, pady=10)
        tk.Button(btn_frame, text="View Patient Details", width=25,command=lambda: self.view_patients_page(employee_id)).grid(row=1, column=2, padx=10, pady=10)
        tk.Button(btn_frame, text="Update Medicine Stock", width=25, command=self.update_medicine_stock).grid(row=2, column=0, padx=10, pady=10)
        tk.Button(btn_frame, text="Add New Medicine Type", width=25, command=self.add_new_medicine_type).grid(row=2, column=1, padx=10, pady=10)
        tk.Button(btn_frame, text="View Suppliers", width=25, command=self.view_suppliers).grid(row=2, column=2, padx=10, pady=10)
        tk.Button(btn_frame, text="Edit My Details", width=25, command=lambda: self.edit_employee_details(employee_id)).grid(row=3, column=0, padx=10, pady=10)
        tk.Button(btn_frame, text="Edit Doctor Details", width=25, command=lambda: self.edit_doctor_details(employee_id)).grid(row=3, column=1, padx=10, pady=10)
        tk.Button(btn_frame, text="View Doctor Details", width=25, command=lambda: self.view_doctors_page(employee_id)).grid(row=3, column=2, padx=10, pady=10)
        tk.Button(btn_frame, text="Add New Doctor", width=25, command=self.add_doctor_page).grid(row=4, column=0, padx=10, pady=10)

    def add_doctor_page(self):
        add_win = tk.Toplevel(self.root)
        add_win.title("Add New Doctor")

        fields = {
            "First Name": None,
            "Last Name": None,
            "Specialization": None,
            "Contact Number": None,
            "Email": None
        }

        for i, field in enumerate(fields):
            tk.Label(add_win, text=field + ":").grid(row=i, column=0, padx=10, pady=5, sticky='e')
            entry = tk.Entry(add_win)
            entry.grid(row=i, column=1, padx=10, pady=5)
            fields[field] = entry

        def submit_doctor():
            first_name = fields["First Name"].get()
            last_name = fields["Last Name"].get()
            specialization = fields["Specialization"].get()
            contact = fields["Contact Number"].get()
            email = fields["Email"].get()

            if not all([first_name, last_name, specialization, contact, email]):
                messagebox.showerror("Error", "Please fill out all fields.")
                return

            try:
                conn = get_db_connection()
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO doctors (first_name, last_name, specialization, contact_number, email)
                    VALUES (%s, %s, %s, %s, %s)
                """, (first_name, last_name, specialization, contact, email))
                conn.commit()
                new_id = cursor.lastrowid
                messagebox.showinfo("Success", f"Doctor added with ID: {new_id}")
                add_win.destroy()
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", str(err))
            finally:
                conn.close()

        tk.Button(add_win, text="Submit", command=submit_doctor).grid(row=len(fields), columnspan=2, pady=15)


    def view_doctors_page(self, employee_id):
        self.clear_widgets()

        # Logout Button
        self.logout_button = tk.Button(self.root, text="Logout", command=self.logout, width=10)
        self.logout_button.place(x=10, y=10)

        # Back Button
        self.back_button = tk.Button(self.root, text="Back", width=10,
                                     command=lambda: self.show_employee_dashboard(employee_id))
        self.back_button.place(x=110, y=10)

        tk.Label(self.root, text="All Doctors", font=("Arial", 16)).pack(pady=10)

        doctors_listbox = tk.Listbox(self.root, width=80)
        doctors_listbox.pack(pady=10)

        # Fetch doctor list
        try:
            mydb = get_db_connection()
            mycursor = mydb.cursor()
            mycursor.execute("SELECT doctor_id, first_name, last_name FROM doctors")
            doctors = mycursor.fetchall()
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", str(err))
            return
        finally:
            try:
                if mydb.is_connected():
                    mycursor.close()
                    mydb.close()
            except:
                pass

        doctor_map = {}
        for doc in doctors:
            did, fname, lname = doc
            display = f"ID: {did} | Name: {fname} {lname}"
            doctors_listbox.insert(tk.END, display)
            doctor_map[display] = did

        detail_text = tk.Text(self.root, height=15, width=80)
        detail_text.pack(pady=10)

        def show_doctor_details(event):
            try:
                selected = doctors_listbox.get(doctors_listbox.curselection())
                did = doctor_map[selected]

                conn = get_db_connection()
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT doctor_id, first_name, last_name, specialization, contact_number, email
                    FROM doctors WHERE doctor_id = %s
                """, (did,))
                ddata = cursor.fetchone()

                detail_text.delete("1.0", tk.END)
                if ddata:
                    detail_text.insert(tk.END, f"Doctor ID: {ddata[0]}\n")
                    detail_text.insert(tk.END, f"Name: {ddata[1]} {ddata[2]}\n")
                    detail_text.insert(tk.END, f"Specialization: {ddata[3]}\n")                    
                    detail_text.insert(tk.END, f"Phone: {ddata[4]}\n")
                    detail_text.insert(tk.END, f"Email: {ddata[5]}\n")
                else:
                    detail_text.insert(tk.END, "No details found.")
            except Exception as e:
                messagebox.showerror("Error", str(e))
            finally:
                try:
                    if conn.is_connected():
                        cursor.close()
                        conn.close()
                except:
                    pass

        doctors_listbox.bind("<<ListboxSelect>>", show_doctor_details)

    
    def edit_doctor_details(self, employee_id):
        self.clear_widgets()

        # Logout Button
        self.logout_button = tk.Button(self.root, text="Logout", command=self.logout, width=10)
        self.logout_button.place(x=10, y=10)

        # Back Button
        back_button = tk.Button(self.root, text="Back", command=lambda: self.show_employee_dashboard(employee_id), width=10)
        back_button.place(x=100, y=10)

        tk.Label(self.root, text="Edit Doctor Details", font=("Arial", 16)).pack(pady=10)

        listbox = tk.Listbox(self.root, width=60)
        listbox.pack(pady=10)

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT doctor_id, first_name, last_name FROM doctors")
        doctors = cursor.fetchall()
        conn.close()

        doctor_map = {}
        for doctor in doctors:
            did, fname, lname = doctor
            display = f"ID: {did} | Name: {fname} {lname}"
            listbox.insert(tk.END, display)
            doctor_map[display] = did

        def open_edit_dialog(event):
            selected = listbox.get(listbox.curselection())
            did = doctor_map[selected]

            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT first_name, last_name, specialization, contact_number, email
                FROM doctors WHERE doctor_id = %s
            """, (did,))
            ddata = cursor.fetchone()

            if not ddata:
                messagebox.showerror("Error", "Doctor not found")
                conn.close()
                return

            edit_window = tk.Toplevel(self.root)
            edit_window.title("Edit Doctor")
            edit_window.geometry("400x400")

            tk.Label(edit_window, text="First Name:").pack()
            fname_entry = tk.Entry(edit_window)
            fname_entry.pack()
            fname_entry.insert(0, ddata[0])

            tk.Label(edit_window, text="Last Name:").pack()
            lname_entry = tk.Entry(edit_window)
            lname_entry.pack()
            lname_entry.insert(0, ddata[1])

            tk.Label(edit_window, text="Specialization:").pack()
            spec_entry = tk.Entry(edit_window)
            spec_entry.pack()
            spec_entry.insert(0, ddata[2])

            tk.Label(edit_window, text="Contact Number:").pack()
            contact_entry = tk.Entry(edit_window)
            contact_entry.pack()
            contact_entry.insert(0, ddata[3])

            tk.Label(edit_window, text="Email:").pack()
            email_entry = tk.Entry(edit_window)
            email_entry.pack()
            email_entry.insert(0, ddata[4])

            def update_doctor():
                new_data = (
                    fname_entry.get(),
                    lname_entry.get(),
                    spec_entry.get(),
                    contact_entry.get(),
                    email_entry.get(),
                    did
                )
                cursor.execute("""
                    UPDATE doctors
                    SET first_name = %s, last_name = %s, specialization = %s,
                        contact_number = %s, email = %s
                    WHERE doctor_id = %s
                """, new_data)
                conn.commit()
                conn.close()
                edit_window.destroy()

                # Refresh doctor list
                self.edit_doctor_details(employee_id)

            tk.Button(edit_window, text="Update", command=update_doctor).pack(pady=10)

        listbox.bind("<<ListboxSelect>>", open_edit_dialog)
    
    def edit_employee_details(self, employee_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT first_name, last_name, role, contact_number, email, salary
            FROM employees WHERE employee_id = %s
        """, (employee_id,))
        employee = cursor.fetchone()
        conn.close()

        if not employee:
            messagebox.showerror("Error", "Employee not found.")
            return

        edit_win = tk.Toplevel(self.root)
        edit_win.title("Edit My Details")
        edit_win.geometry("400x400")
        edit_win.configure(bg="#f0f0f0")

        fields = ["First Name", "Last Name", "Role", "Contact Number", "Email", "Salary"]
        entries = []

        for i, field in enumerate(fields):
            tk.Label(edit_win, text=field + ":", font=("Arial", 11), bg="#f0f0f0").grid(row=i, column=0, padx=10, pady=5, sticky="w")
            entry = tk.Entry(edit_win, width=30)
            entry.insert(0, str(employee[i]))
            entry.grid(row=i, column=1, padx=10, pady=5)
            entries.append(entry)

        def save_changes():
            updated_data = [e.get().strip() for e in entries]

            if any(not val for val in updated_data):
                messagebox.showerror("Error", "Please fill all fields.")
                return

            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE employees 
                SET first_name = %s, last_name = %s, role = %s, 
                    contact_number = %s, email = %s, salary = %s 
                WHERE employee_id = %s
            """, (*updated_data, employee_id))
            conn.commit()
            conn.close()

            messagebox.showinfo("Success", "Your details have been updated.")
            edit_win.destroy()
            self.show_employee_dashboard(employee_id)  # Refresh view

        tk.Button(edit_win, text="Save Changes", command=save_changes, width=20, bg="#4CAF50", fg="white").grid(row=len(fields), column=0, columnspan=2, pady=20)


    def prescribe_medicine(self, doctor_id):
        prescribe_win = tk.Toplevel(self.root)
        prescribe_win.title("Prescribe Medicine")
        prescribe_win.geometry("600x500")

        # --- Fetch patients for dropdown ---
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT patient_id, first_name, last_name FROM patients")
        patients = cursor.fetchall()

        patient_map = {}
        patient_options = []
        for p in patients:
            pid, fname, lname = p
            label = f"{pid} - {fname} {lname}"
            patient_map[label] = pid
            patient_options.append(label)

        tk.Label(prescribe_win, text="Select Patient:").pack()
        selected_patient = ttk.Combobox(prescribe_win, values=patient_options, state="readonly")
        selected_patient.pack(pady=5)

        # --- Prescription Notes ---
        tk.Label(prescribe_win, text="Prescription Notes:").pack()
        notes_text = tk.Text(prescribe_win, height=4, width=60)
        notes_text.pack(pady=5)

        # --- Medicine Frame ---
        medicine_frame = tk.Frame(prescribe_win)
        medicine_frame.pack(pady=10)

        # Fetch medicines from DB
        cursor.execute("SELECT medicine_id, name FROM medicines WHERE quantity_in_stock > 0")
        medicines = cursor.fetchall()
        conn.close()

        med_map = {f"{mid} - {name}": mid for mid, name in medicines}
        med_options = list(med_map.keys())

        # Store medicine rows dynamically
        medicine_entries = []

        def add_medicine_row():
            row = tk.Frame(medicine_frame)
            row.pack(pady=2)

            tk.Label(row, text="Medicine:").pack(side=tk.LEFT)
            med_combo = ttk.Combobox(row, values=med_options, state="readonly", width=30)
            med_combo.pack(side=tk.LEFT, padx=5)

            tk.Label(row, text="Quantity:").pack(side=tk.LEFT)
            qty_entry = tk.Entry(row, width=5)
            qty_entry.pack(side=tk.LEFT)

            tk.Label(row, text="Dosage:").pack(side=tk.LEFT)
            dose_entry = tk.Entry(row, width=10)
            dose_entry.pack(side=tk.LEFT)

            medicine_entries.append((med_combo, qty_entry, dose_entry))

        # Add initial medicine row
        add_medicine_row()

        tk.Button(prescribe_win, text="+ Add Medicine", command=add_medicine_row).pack(pady=5)

        # Submit Prescription
        def submit_prescription():
            if not selected_patient.get():
                messagebox.showerror("Error", "Please select a patient.")
                return

            patient_id = patient_map[selected_patient.get()]
            notes = notes_text.get("1.0", tk.END).strip()

            conn = get_db_connection()
            cursor = conn.cursor()

            # Insert into prescriptions table
            cursor.execute("""
                INSERT INTO prescriptions (patient_id, doctor_id, prescription_date, notes)
                VALUES (%s, %s, CURDATE(), %s)
            """, (patient_id, doctor_id, notes))
            prescription_id = cursor.lastrowid

            # Insert medicines
            for med_combo, qty_entry, dose_entry in medicine_entries:
                med = med_combo.get()
                qty = qty_entry.get()
                dose = dose_entry.get()

                if med and qty and dose:
                    med_id = med_map[med]
                    try:
                        cursor.execute("""
                            INSERT INTO prescription_medicines (prescription_id, medicine_id, quantity, dosage)
                            VALUES (%s, %s, %s, %s)
                        """, (prescription_id, med_id, qty, dose))
                    except Exception as e:
                        conn.rollback()
                        messagebox.showerror("Error", f"Failed to add medicine: {e}")
                        conn.close()
                        return

            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Prescription added successfully!")
            prescribe_win.destroy()

        tk.Button(prescribe_win, text="Submit Prescription", command=submit_prescription).pack(pady=10)

    def view_suppliers(self):
        view_window = tk.Toplevel(self.root)
        view_window.title("View Suppliers")
        view_window.geometry("700x500")

        tk.Label(view_window, text="Select a Supplier", font=("Arial", 14, "bold")).pack(pady=10)

        # Listbox for Supplier IDs and Names
        listbox = tk.Listbox(view_window, height=10, width=60, font=("Arial", 12))
        listbox.pack(pady=10)

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT supplier_id, name, contact_person, contact_number, address, email FROM suppliers")
        suppliers = cursor.fetchall()
        conn.close()

        supplier_dict = {}  # Map from display string to full data
        for supplier in suppliers:
            sid, name, contact_person, number, address, email = supplier
            display = f"{sid} - {name}"
            listbox.insert(tk.END, display)
            supplier_dict[display] = supplier

        # Frame for full supplier details
        details_frame = tk.Frame(view_window)
        details_frame.pack(pady=20)

        detail_labels = {}
        fields = ["Supplier ID", "Name", "Contact Person", "Contact Number", "Address", "Email"]

        for i, field in enumerate(fields):
            tk.Label(details_frame, text=field + ":", font=("Arial", 12, "bold")).grid(row=i, column=0, sticky="w", padx=10, pady=5)
            lbl = tk.Label(details_frame, text="", font=("Arial", 12), bg="white", anchor="w", width=40, relief="sunken")
            lbl.grid(row=i, column=1, sticky="w", padx=10, pady=5)
            detail_labels[field] = lbl

        # Display details when a supplier is selected
        def show_details(event):
            selected = listbox.get(listbox.curselection())
            sid, name, contact_person, number, address, email = supplier_dict[selected]

            detail_labels["Supplier ID"].config(text=str(sid))
            detail_labels["Name"].config(text=name)
            detail_labels["Contact Person"].config(text=contact_person)
            detail_labels["Contact Number"].config(text=number)
            detail_labels["Address"].config(text=address)
            detail_labels["Email"].config(text=email)

        listbox.bind("<<ListboxSelect>>", show_details)

    def add_new_medicine_type(self):
        add_window = tk.Toplevel(self.root)
        add_window.title("Add New Medicine")
        add_window.geometry("400x500")

        fields = ["Name", "Brand", "Category", "Price", "Quantity in Stock", "Expiry Date (YYYY-MM-DD)"]
        entries = {}

        for i, field in enumerate(fields):
            tk.Label(add_window, text=field + ":").grid(row=i, column=0, pady=5, padx=10, sticky="w")
            entry = tk.Entry(add_window)
            entry.grid(row=i, column=1, pady=5, padx=10)
            entries[field] = entry

        # Supplier dropdown
        tk.Label(add_window, text="Supplier:").grid(row=len(fields), column=0, pady=5, padx=10, sticky="w")
        supplier_dropdown = ttk.Combobox(add_window, state="readonly")
        supplier_dropdown.grid(row=len(fields), column=1, pady=5, padx=10)

        # Fetch suppliers
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT supplier_id, name FROM suppliers")
        suppliers = cursor.fetchall()
        supplier_map = {f"{name} (ID: {sid})": sid for sid, name in suppliers}
        supplier_dropdown['values'] = list(supplier_map.keys())

        def submit_medicine():
            try:
                name = entries["Name"].get()
                brand = entries["Brand"].get()
                category = entries["Category"].get()
                price = float(entries["Price"].get())
                quantity = int(entries["Quantity in Stock"].get())
                expiry_date = entries["Expiry Date (YYYY-MM-DD)"].get()
                selected_supplier = supplier_dropdown.get()

                if not all([name, brand, category, expiry_date, selected_supplier]):
                    messagebox.showerror("Error", "Please fill all fields.")
                    return

                supplier_id = supplier_map[selected_supplier]

                cursor.execute("""
                    INSERT INTO medicines (name, brand, category, price, quantity_in_stock, expiry_date, supplier_id)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                """, (name, brand, category, price, quantity, expiry_date, supplier_id))
                conn.commit()
                messagebox.showinfo("Success", f"Medicine '{name}' added successfully!")
                add_window.destroy()
            except Exception as e:
                messagebox.showerror("Database Error", str(e))
            finally:
                cursor.close()
                conn.close()

        tk.Button(add_window, text="Add Medicine", command=submit_medicine).grid(row=len(fields)+2, column=0, columnspan=2, pady=20)


    def update_medicine_stock(self):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT medicine_id, name, quantity_in_stock FROM medicines")
        medicines = cursor.fetchall()
        conn.close()

        if not medicines:
            messagebox.showinfo("No Medicines", "No medicines available to update.")
            return

        dialog = tk.Toplevel(self.root)
        dialog.title("Update Medicine Stock")
        dialog.geometry("400x250")

        tk.Label(dialog, text="Select Medicine:").pack(pady=5)
        med_var = tk.StringVar()
        med_dropdown = ttk.Combobox(dialog, textvariable=med_var, width=50, state="readonly")
        med_map = {}
        dropdown_items = []

        for mid, name, qty in medicines:
            label = f"ID: {mid} | Name: {name} | Current Stock: {qty}"
            dropdown_items.append(label)
            med_map[label] = (mid, name, qty)

        med_dropdown["values"] = dropdown_items
        med_dropdown.pack(pady=5)

        tk.Label(dialog, text="Add Quantity:").pack(pady=5)
        qty_entry = tk.Entry(dialog)
        qty_entry.pack(pady=5)

        def update_stock():
            selected = med_var.get()
            if not selected or selected not in med_map:
                messagebox.showerror("Error", "Please select a valid medicine.")
                return

            try:
                added_qty = int(qty_entry.get())
                if added_qty < 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Error", "Enter a valid non-negative number.")
                return

            mid, name, prev_qty = med_map[selected]
            new_qty = prev_qty + added_qty

            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("UPDATE medicines SET quantity_in_stock = %s WHERE medicine_id = %s", (new_qty, mid))
            conn.commit()
            conn.close()

            messagebox.showinfo("Stock Updated", f"Medicine: {name}\nStock updated from {prev_qty} to {new_qty}")
            dialog.destroy()

        tk.Button(dialog, text="Update Stock", command=update_stock).pack(pady=15)

    def edit_patient_details(self, employee_id):
        self.clear_widgets()
        self.logout_button = tk.Button(self.root, text="Logout", command=self.logout, width=10)
        self.logout_button.place(x=10, y=10)

        back_button = tk.Button(self.root, text="Back", command=lambda: self.show_employee_dashboard(employee_id), width=10)
        back_button.place(x=100, y=10)

        tk.Label(self.root, text="Edit Patient Details", font=("Arial", 16)).pack(pady=10)

        listbox = tk.Listbox(self.root, width=60)
        listbox.pack(pady=10)

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT patient_id, first_name, last_name FROM patients")
        patients = cursor.fetchall()
        conn.close()

        patient_map = {}
        for patient in patients:
            pid, fname, lname = patient
            display = f"ID: {pid} | Name: {fname} {lname}"
            listbox.insert(tk.END, display)
            patient_map[display] = pid

        def open_edit_dialog(event):
            selected = listbox.get(listbox.curselection())
            pid = patient_map[selected]

            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT first_name, last_name, date_of_birth, gender, address, contact_number, email
                FROM patients WHERE patient_id = %s
            """, (pid,))
            pdata = cursor.fetchone()

            if not pdata:
                messagebox.showerror("Error", "Patient not found")
                conn.close()
                return

            edit_window = tk.Toplevel(self.root)
            edit_window.title("Edit Patient")
            edit_window.geometry("450x450")

            tk.Label(edit_window, text="First Name:").pack()
            fname_entry = tk.Entry(edit_window)
            fname_entry.pack()
            fname_entry.insert(0, pdata[0])

            tk.Label(edit_window, text="Last Name:").pack()
            lname_entry = tk.Entry(edit_window)
            lname_entry.pack()
            lname_entry.insert(0, pdata[1])

            tk.Label(edit_window, text="Date of Birth:").pack()
            dob_entry = tk.Entry(edit_window)
            dob_entry.pack()
            dob_entry.insert(0, pdata[2])

            tk.Label(edit_window, text="Gender:").pack()
            gender_entry = tk.Entry(edit_window)
            gender_entry.pack()
            gender_entry.insert(0, pdata[3])

            tk.Label(edit_window, text="Address:").pack()
            address_entry = tk.Entry(edit_window)
            address_entry.pack()
            address_entry.insert(0, pdata[4])

            tk.Label(edit_window, text="Phone:").pack()
            phone_entry = tk.Entry(edit_window)
            phone_entry.pack()
            phone_entry.insert(0, pdata[5])

            tk.Label(edit_window, text="Email:").pack()
            email_entry = tk.Entry(edit_window)
            email_entry.pack()
            email_entry.insert(0, pdata[6])

            def update_patient():
                new_data = (
                    fname_entry.get(),
                    lname_entry.get(),
                    dob_entry.get(),
                    gender_entry.get(),
                    address_entry.get(),
                    phone_entry.get(),
                    email_entry.get(),
                    pid
                )
                cursor.execute("""
                    UPDATE patients
                    SET first_name = %s, last_name = %s, date_of_birth = %s,
                        gender = %s, address = %s, contact_number = %s, email= %s
                    WHERE patient_id = %s
                """, new_data)
                conn.commit()
                conn.close()
                edit_window.destroy()
                self.edit_patient_details(employee_id)  # Refresh with employee ID

            tk.Button(edit_window, text="Update", command=update_patient).pack(pady=10)

        listbox.bind("<<ListboxSelect>>", open_edit_dialog)

    def view_patients_page(self, employee_id):
        self.clear_widgets()

        # Logout Button
        self.logout_button = tk.Button(self.root, text="Logout", command=self.logout, width=10)
        self.logout_button.place(x=10, y=10)

        # Back Button
        self.back_button = tk.Button(self.root, text="Back", width=10,
                                     command=lambda: self.show_employee_dashboard(employee_id))
        self.back_button.place(x=110, y=10)

        tk.Label(self.root, text="All Patients", font=("Arial", 16)).pack(pady=10)
        
        patients_listbox = tk.Listbox(self.root, width=80)
        patients_listbox.pack(pady=10)

        # Open fresh connection to fetch patient list
        try:
            mydb = get_db_connection()
            mycursor = mydb.cursor()
            mycursor.execute("SELECT patient_id, first_name, last_name FROM patients")
            patients = mycursor.fetchall()
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", str(err))
            return
        finally:
            try:
                if mydb.is_connected():
                    mycursor.close()
                    mydb.close()
            except:
                pass

        # Mapping for selection
        patient_map = {}
        for patient in patients:
            pid, fname, lname = patient
            display = f"ID: {pid} | Name: {fname} {lname}"
            patients_listbox.insert(tk.END, display)
            patient_map[display] = pid

        detail_text = tk.Text(self.root, height=15, width=80)
        detail_text.pack(pady=10)

        # ⬇️ Callback with new connection
        def show_patient_details(event):
            try:
                selected = patients_listbox.get(patients_listbox.curselection())
                pid = patient_map[selected]

                conn = get_db_connection()
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT patient_id, first_name, last_name, date_of_birth, gender, address, contact_number, email
                    FROM patients WHERE patient_id = %s
                """, (pid,))
                pdata = cursor.fetchone()

                detail_text.delete("1.0", tk.END)
                if pdata:
                    detail_text.insert(tk.END, f"Patient ID: {pdata[0]}\n")
                    detail_text.insert(tk.END, f"Name: {pdata[1]} {pdata[2]}\n")
                    detail_text.insert(tk.END, f"DOB: {pdata[3]}\n")
                    detail_text.insert(tk.END, f"Gender: {pdata[4]}\n")
                    detail_text.insert(tk.END, f"Address: {pdata[5]}\n")
                    detail_text.insert(tk.END, f"Phone: {pdata[6]}\n")
                    detail_text.insert(tk.END, f"Email: {pdata[7]}\n")
                else:
                    detail_text.insert(tk.END, "No details found.")
            except Exception as e:
                messagebox.showerror("Error", str(e))
            finally:
                try:
                    if conn.is_connected():
                        cursor.close()
                        conn.close()
                except:
                    pass

        # Bind selection
        patients_listbox.bind("<<ListboxSelect>>", show_patient_details)

    def add_patient_page(self):
        add_win = tk.Toplevel(self.root)
        add_win.title("Add New Patient")

        fields = {
            "First Name": None,
            "Last Name": None,
            "Date of Birth (YYYY-MM-DD)": None,
            "Gender": None,
            "Contact Number": None,
            "Address": None,
            "Email": None
        }

        # Labels and entries
        for i, field in enumerate(fields):
            tk.Label(add_win, text=field + ":").grid(row=i, column=0, padx=10, pady=5, sticky='e')

            if field == "Gender":
                gender_var = tk.StringVar(add_win)
                gender_var.set("Male")
                gender_menu = ttk.Combobox(add_win, textvariable=gender_var, values=["Male", "Female", "Other"], state="readonly")
                gender_menu.grid(row=i, column=1, padx=10, pady=5)
                fields[field] = gender_var
            elif field == "Address":
                address_text = tk.Text(add_win, height=3, width=30)
                address_text.grid(row=i, column=1, padx=10, pady=5)
                fields[field] = address_text
            else:
                entry = tk.Entry(add_win)
                entry.grid(row=i, column=1, padx=10, pady=5)
                fields[field] = entry

        def submit_patient():
            first_name = fields["First Name"].get()
            last_name = fields["Last Name"].get()
            dob = fields["Date of Birth (YYYY-MM-DD)"].get()
            gender = fields["Gender"].get()
            contact = fields["Contact Number"].get()
            address = fields["Address"].get("1.0", "end-1c")
            email = fields["Email"].get()

            if not all([first_name, last_name, dob, gender, contact, address, email]):
                messagebox.showerror("Error", "Please fill out all fields.")
                return

            try:
                conn = get_db_connection()
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO patients (first_name, last_name, date_of_birth, gender, contact_number, address, email)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                """, (first_name, last_name, dob, gender, contact, address, email))
                conn.commit()
                new_id = cursor.lastrowid
                messagebox.showinfo("Success", f"Patient added with ID: {new_id}")
                add_win.destroy()
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", str(err))
            finally:
                conn.close()

        tk.Button(add_win, text="Submit", command=submit_patient).grid(row=len(fields), columnspan=2, pady=15)
    
    def view_medicine_stock(self):
        stock_win = tk.Toplevel(self.root)
        stock_win.title("Medicine Stock")

        tree = ttk.Treeview(stock_win, columns=("ID", "Name", "Brand", "Category", "Price", "Stock", "Expiry"), show="headings")
        for col in tree["columns"]:
            tree.heading(col, text=col)
        tree.pack(expand=True, fill=tk.BOTH)

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT medicine_id, name, brand, category, price, quantity_in_stock, expiry_date FROM medicines")
        for row in cursor.fetchall():
            tree.insert("", tk.END, values=row)
        conn.close()


    def view_bills_page(self, employee_id):
        self.clear_widgets()

        # Logout Button
        self.logout_button = tk.Button(self.root, text="Logout", command=self.logout, width=10)
        self.logout_button.place(x=10, y=10)

        # Back Button beside Logout
        self.back_button = tk.Button(self.root, text="Back", width=10, command=lambda: self.show_employee_dashboard(employee_id))
        self.back_button.place(x=100, y=10)

        tk.Label(self.root, text="All Bills", font=("Arial", 16)).pack(pady=50)

        bills_listbox = tk.Listbox(self.root, width=80)
        bills_listbox.pack(pady=10)

        mydb = get_db_connection()
        mycursor = mydb.cursor()

        # Fetch all bills
        mycursor.execute("""
            SELECT billing.bill_id, billing.patient_id, patients.first_name, patients.last_name, billing.total_amount
            FROM billing
            JOIN patients ON billing.patient_id = patients.patient_id
        """)
        bills = mycursor.fetchall()

        bill_id_map = {}

        for bill in bills:
            bill_id, patient_id, first_name, last_name, total_amount = bill
            display_text = f"Bill No: {bill_id} | Patient: {first_name} {last_name} | Amount: ₹{total_amount}"
            bills_listbox.insert(tk.END, display_text)
            bill_id_map[display_text] = bill_id

        detail_text = tk.Text(self.root, height=15, width=80)
        detail_text.pack(pady=10)

        def show_bill_details(event):
            selected = bills_listbox.get(bills_listbox.curselection())
            bill_id = bill_id_map[selected]

            # Open fresh connection for selection
            mydb = get_db_connection()
            mycursor = mydb.cursor()

            # Fetch bill items
            mycursor.execute("""
                SELECT bill_items.medicine_id, medicines.name, bill_items.quantity
                FROM bill_items
                JOIN medicines ON bill_items.medicine_id = medicines.medicine_id
                WHERE bill_items.bill_id = %s
            """, (bill_id,))
            items = mycursor.fetchall()

            # Get patient name & total amount
            mycursor.execute("""
                SELECT patients.first_name, patients.last_name, billing.total_amount
                FROM billing
                JOIN patients ON billing.patient_id = patients.patient_id
                WHERE billing.bill_id = %s
            """, (bill_id,))
            patient_info = mycursor.fetchone()
            first_name, last_name, total_amount = patient_info

            # Show details
            detail_text.delete("1.0", tk.END)
            detail_text.insert(tk.END, f"Bill No: {bill_id}\n")
            detail_text.insert(tk.END, f"Patient Name: {first_name} {last_name}\n")
            detail_text.insert(tk.END, f"Total Amount: ₹{total_amount}\n\n")
            detail_text.insert(tk.END, "Medicines Purchased:\n")
            detail_text.insert(tk.END, "---------------------------------------\n")

            for med_id, med_name, qty in items:
                detail_text.insert(tk.END, f"ID: {med_id} | Name: {med_name} | Quantity: {qty}\n")

            # Close connection
            mydb.close()

        bills_listbox.bind("<<ListboxSelect>>", show_bill_details)
        mydb.close()
        
    def generate_bill_page(self):
        bill_win = tk.Toplevel(self.root)
        bill_win.title("Generate Bill")

        tk.Label(bill_win, text="Patient ID:").grid(row=0, column=0, padx=10, pady=5)
        patient_entry = tk.Entry(bill_win)
        patient_entry.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(bill_win, text="Status:").grid(row=1, column=0, padx=10, pady=5)
        status_var = tk.StringVar()
        status_dropdown = ttk.Combobox(bill_win, textvariable=status_var, values=["Paid", "Pending","Cancelled"])
        status_dropdown.grid(row=1, column=1, padx=10, pady=5)
        status_dropdown.set("Unpaid")

        tk.Label(bill_win, text="Medicine ID").grid(row=2, column=0)
        tk.Label(bill_win, text="Quantity").grid(row=2, column=1)

        med_entries = []

        def add_medicine_row():
            row = len(med_entries) + 3
            med_entry = tk.Entry(bill_win)
            qty_entry = tk.Entry(bill_win)
            med_entry.grid(row=row, column=0, padx=5, pady=5)
            qty_entry.grid(row=row, column=1, padx=5, pady=5)
            med_entries.append((med_entry, qty_entry))

        def submit_bill():
            patient_id = patient_entry.get()
            status = status_var.get()

            if not patient_id:
                messagebox.showerror("Input Error", "Patient ID is required")
                return

            conn = get_db_connection()
            cursor = conn.cursor()

            total = 0
            bill_items = []

            for med_entry, qty_entry in med_entries:
                med_id = med_entry.get()
                try:
                    qty = int(qty_entry.get())
                except ValueError:
                    messagebox.showerror("Error", "Invalid quantity entered")
                    conn.close()
                    return

                cursor.execute("SELECT price, quantity_in_stock FROM medicines WHERE medicine_id = %s", (med_id,))
                result = cursor.fetchone()
                if not result:
                    messagebox.showerror("Error", f"Medicine ID {med_id} not found")
                    conn.close()
                    return
                price, stock = result
                if stock < qty:
                    messagebox.showerror("Error", f"Not enough stock for Medicine ID {med_id}")
                    conn.close()
                    return

                total += price * qty
                bill_items.append((med_id, qty, price))

            try:
                cursor.execute(
                    "INSERT INTO billing (patient_id, total_amount, bill_date, status) VALUES (%s, %s, NOW(), %s)",
                    (patient_id, total, status)
                )
                bill_id = cursor.lastrowid

                for med_id, qty, _ in bill_items:
                    cursor.execute("INSERT INTO bill_items (bill_id, medicine_id, quantity) VALUES (%s, %s, %s)",
                                   (bill_id, med_id, qty))
                    cursor.execute("UPDATE medicines SET quantity_in_stock = quantity_in_stock - %s WHERE medicine_id = %s",
                                   (qty, med_id))

                conn.commit()
                messagebox.showinfo("Success", f"Bill ID {bill_id} generated successfully")
                bill_win.destroy()
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", str(err))
                conn.rollback()
            finally:
                conn.close()

        add_medicine_row()  # add first row by default

        tk.Button(bill_win, text="Add More Medicines", command=add_medicine_row).grid(row=999, column=0, pady=10)
        tk.Button(bill_win, text="Submit Bill", command=submit_bill).grid(row=999, column=1, pady=10)


    def show_doctor_prescription_details(self, event):
        selection = self.prescription_listbox.curselection()
        if not selection:
            return

        pres_id = self.prescription_id_map[selection[0]]

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT p.prescription_date, p.notes, pa.first_name, pa.last_name
            FROM prescriptions p
            JOIN patients pa ON p.patient_id = pa.patient_id
            WHERE p.prescription_id = %s
        """, (pres_id,))
        pres_data = cursor.fetchone()

        cursor.execute("""
            SELECT m.name, pm.quantity, pm.dosage
            FROM prescription_medicines pm
            JOIN medicines m ON pm.medicine_id = m.medicine_id
            WHERE pm.prescription_id = %s
        """, (pres_id,))
        meds = cursor.fetchall()

        conn.close()

        if pres_data:
            date, notes, pat_fname, pat_lname = pres_data
            detail_text = f"Patient: {pat_fname} {pat_lname}\nDate: {date}\nPrescription ID: {pres_id}\nNotes: {notes}\n\nMedicines:\n"
            for med_name, qty, dosage in meds:
                detail_text += f"- {med_name}: {qty} unit(s), {dosage}\n"
            self.detail_label.config(text=detail_text)

if __name__ == "__main__":
    root = tk.Tk()
    app = LoginApp(root)
    root.mainloop()
