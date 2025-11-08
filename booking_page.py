import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry  # Import DateEntry for selecting the date
import sqlite3

class TrainReservationSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Train Reservation System")
        self.root.geometry("1000x700")
        self.root.configure(bg="#e6f7ff")  # Light blue background for main window

        # Initialize Database
        self.setup_database()

        # Initialize Variables
        self.trains = {
            "Train A": {f"Compartment {i} Seat {j}": "Available" for i in range(1, 6) for j in range(1, 9)},
            "Train B": {f"Compartment {i} Seat {j}": "Available" for i in range(1, 6) for j in range(1, 9)},
            "Train C": {f"Compartment {i} Seat {j}": "Available" for i in range(1, 6) for j in range(1, 9)},
        }

        # Create Tab Control (Booking History tab first, Booking tab second)
        self.tab_control = ttk.Notebook(root)
        self.history_tab = ttk.Frame(self.tab_control)  # History Tab
        self.booking_tab = ttk.Frame(self.tab_control)  # Booking Tab

        self.tab_control.add(self.history_tab, text="Booking History")
        self.tab_control.add(self.booking_tab, text="Book Tickets")
        self.tab_control.pack(expand=1, fill="both")

        # Create Booking History Tab contents
        self.create_history_tab()

        # Create Booking Tab contents
        self.create_booking_tab()

    def setup_database(self):
        """Sets up the SQLite database and the required table."""
        self.conn = sqlite3.connect('train_reservation.db')
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                age INTEGER,
                date TEXT,
                train TEXT,
                coach INTEGER,
                seat TEXT,
                payment_status TEXT
            )
        """)

        self.conn.commit()

    def create_booking_tab(self):
        """Create the Booking Tab"""
        tk.Label(
            self.booking_tab,
            text="Train Reservation System",
            font=("Arial", 20, "bold"),
            bg="#e6f7ff",
            fg="#3333ff"
        ).pack(pady=20)

        frame = tk.Frame(self.booking_tab, bg="#e6f7ff", bd=2, relief="ridge")
        frame.pack(pady=20)

        # From and To locations
        tk.Label(frame, text="From:", bg="#e6f7ff", font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=5)
        from_entry = tk.Entry(frame, font=("Arial", 12), bg="#ffffff", fg="#333333")
        from_entry.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(frame, text="To:", bg="#e6f7ff", font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=5)
        to_entry = tk.Entry(frame, font=("Arial", 12), bg="#ffffff", fg="#333333")
        to_entry.grid(row=1, column=1, padx=10, pady=5)

        # Select Train
        tk.Label(frame, text="Available Trains:", bg="#e6f7ff", font=("Arial", 12)).grid(row=2, column=0, padx=10, pady=5)
        self.train_dropdown = ttk.Combobox(frame, state="readonly", font=("Arial", 12))
        self.train_dropdown.grid(row=2, column=1, padx=10, pady=5)

        def update_trains():
            """Filter trains based on the 'From' and 'To' locations"""
            from_location = from_entry.get().strip()
            to_location = to_entry.get().strip()

            if not from_location or not to_location:
                self.train_dropdown["values"] = []
                return

            available_trains = list(self.trains.keys())
            self.train_dropdown["values"] = available_trains

        self.train_dropdown.bind("<<ComboboxSelected>>", lambda e: self.ask_for_coach())

        tk.Button(frame, text="Search Trains", command=update_trains, bg="#3399ff", fg="white", font=("Arial", 12, "bold")).grid(row=2, column=2, padx=10)

    def create_history_tab(self):
        """Create the Booking History Tab"""
        tk.Label(
            self.history_tab,
            text="Booking History",
            font=("Arial", 20, "bold"),
            bg="#e6f7ff",
            fg="#3333ff"
        ).pack(pady=20)

        frame = tk.Frame(self.history_tab, bg="#e6f7ff", bd=2, relief="ridge")
        frame.pack(pady=20)

        # Create a Treeview to display the booking history
        columns = ("ID", "Name", "Age", "Date of Journey", "Train", "Coach", "Seat", "Payment Status")
        self.history_tree = ttk.Treeview(frame, columns=columns, show="headings", height=15)
        self.history_tree.pack()

        # Define the headings for each column
        for col in columns:
            self.history_tree.heading(col, text=col, anchor="w")
            self.history_tree.column(col, width=100, anchor="w")

        # Fetch the booking history from the database and insert it into the Treeview
        self.fetch_booking_history()

        # Add a button to navigate to the booking tab
        tk.Button(
            self.history_tab,
            text="Book Tickets",
            command=self.show_booking_tab,
            bg="#3399ff", fg="white", font=("Arial", 12, "bold")
        ).pack(pady=20)

    def show_booking_tab(self):
        """Switch to the Booking Tab"""
        self.tab_control.select(self.booking_tab)

    def fetch_booking_history(self):
        """Fetch booking history from the database and display it in the Treeview"""
        # Clear any existing data in the Treeview
        for row in self.history_tree.get_children():
            self.history_tree.delete(row)

        # Retrieve booking data from the database
        self.cursor.execute("SELECT * FROM bookings")
        bookings = self.cursor.fetchall()

        # Insert the booking data into the Treeview
        for booking in bookings:
            self.history_tree.insert("", "end", values=booking)

    def ask_for_coach(self):
        """Ask for coach type (AC/General)"""
        train_name = self.train_dropdown.get()
        if not train_name:
            messagebox.showerror("Error", "Please select a train first!")
            return

        coach_window = tk.Toplevel(self.root)
        coach_window.title(f"Select Coach for {train_name}")
        coach_window.geometry("400x300")
        coach_window.configure(bg="#e6f7ff")

        tk.Label(
            coach_window,
            text=f"Select Coach Type for {train_name}",
            font=("Arial", 16, "bold"),
            bg="#e6f7ff",
            fg="#3333ff"
        ).pack(pady=20)

        def proceed_with_coach_selection():
            coach_type = coach_type_var.get()
            if not coach_type:
                messagebox.showerror("Error", "Please select a coach type!")
                return

            coach_window.destroy()
            self.select_coach_number(train_name, coach_type)

        coach_type_var = tk.StringVar(value="")
        tk.Radiobutton(coach_window, text="AC Coach (1-5)", variable=coach_type_var, value="AC", font=("Arial", 12), bg="#e6f7ff").pack(pady=10)
        tk.Radiobutton(coach_window, text="General Coach (6-10)", variable=coach_type_var, value="General", font=("Arial", 12), bg="#e6f7ff").pack(pady=10)

        tk.Button(coach_window, text="Submit", command=proceed_with_coach_selection, bg="#3399ff", fg="white", font=("Arial", 12, "bold")).pack(pady=20)

    def select_coach_number(self, train_name, coach_type):
        """Select a coach number based on the type (AC or General)"""
        coach_number_window = tk.Toplevel(self.root)
        coach_number_window.title(f"Select Coach Number for {train_name}")
        coach_number_window.geometry("400x300")
        coach_number_window.configure(bg="#e6f7ff")

        tk.Label(
            coach_number_window,
            text=f"Select Coach Number for {train_name} ({coach_type})",
            font=("Arial", 16, "bold"),
            bg="#e6f7ff",
            fg="#3333ff"
        ).pack(pady=20)

        coach_numbers = list(range(1, 6)) if coach_type == "AC" else list(range(6, 11))
        coach_number_var = tk.StringVar(value="")

        def proceed_with_coach_number():
            selected_coach = coach_number_var.get()
            if not selected_coach:
                messagebox.showerror("Error", "Please select a coach number!")
                return

            coach_number_window.destroy()
            self.show_seat_display(train_name, selected_coach)

        coach_number_dropdown = ttk.Combobox(coach_number_window, textvariable=coach_number_var, values=coach_numbers, state="readonly", font=("Arial", 12))
        coach_number_dropdown.pack(pady=20)

        tk.Button(coach_number_window, text="Submit", command=proceed_with_coach_number, bg="#3399ff", fg="white", font=("Arial", 12, "bold")).pack(pady=20)

    def show_seat_display(self, train_name, selected_coach):
        """Display seats in a coach layout"""
        seat_window = tk.Toplevel(self.root)
        seat_window.title(f"Seat Layout for {train_name} - Coach {selected_coach}")
        seat_window.geometry("600x600")
        seat_window.configure(bg="#ccf2ff")

        tk.Label(
            seat_window,
            text=f"Seat Layout for {train_name} - Coach {selected_coach}",
            font=("Arial", 16, "bold"),
            bg="#ccf2ff",
            fg="#333399"
        ).pack(pady=10)

        seat_frame = tk.Frame(seat_window, bg="#ccf2ff")
        seat_frame.pack(pady=20)

        # Define a set of unavailable seats (for demonstration purposes)
        # This can be dynamically fetched based on the actual booked seats.
        unavailable_seats = {"Seat 1", "Seat 3", "Seat 7", "Seat 9", "Seat 12", "Seat 15"}  # Example unavailable seats

        # Create seats for 50
        seats = [f"Seat {i}" for i in range(1, 51)]
        row = 0
        column = 0
        for seat in seats:
            # Disable the button if the seat is unavailable
            if seat in unavailable_seats:
                seat_button = tk.Button(
                    seat_frame, text=seat, width=8, height=2, font=("Arial", 10),
                    state="disabled", bg="gray"
                )
            else:
                seat_button = tk.Button(
                    seat_frame, text=seat, width=8, height=2, font=("Arial", 10),
                    command=lambda seat=seat: self.confirm_seat(train_name, selected_coach, seat)
                )

            seat_button.grid(row=row, column=column, padx=5, pady=5)
            column += 1
            if column == 10:
                column = 0
                row += 1



    def confirm_seat(self, train_name, coach, seat):
        """Confirm the selected seat"""
        confirmation_window = tk.Toplevel(self.root)
        confirmation_window.title("Confirm Seat")
        confirmation_window.geometry("400x300")
        confirmation_window.configure(bg="#ccf2ff")

        tk.Label(
            confirmation_window,
            text=f"Are you sure you want to book {seat} in Coach {coach} of {train_name}?",
            font=("Arial", 14, "bold"),
            bg="#ccf2ff",
            fg="#333399"
        ).pack(pady=20)

        tk.Button(
            confirmation_window,
            text="Confirm",
            bg="#3399ff",
            fg="white",
            font=("Arial", 12, "bold"),
            command=lambda: self.enter_details(confirmation_window, train_name, coach, seat)
        ).pack(pady=10)

        tk.Button(
            confirmation_window,
            text="Cancel",
            bg="#ff4d4d",
            fg="white",
            font=("Arial", 12, "bold"),
            command=confirmation_window.destroy
        ).pack(pady=10)

    def enter_details(self, confirmation_window, train_name, coach, seat):
        """Enter details for booking"""
        confirmation_window.destroy()

        # Create a window to collect passenger details
        details_window = tk.Toplevel(self.root)
        details_window.title("Passenger Details")
        details_window.geometry("500x500")
        details_window.configure(bg="#ccf2ff")

        tk.Label(
            details_window,
            text=f"Enter your details to book {seat} in Coach {coach} of {train_name}",
            font=("Arial", 16, "bold"),
            bg="#ccf2ff",
            fg="#333399"
        ).pack(pady=20)

        # Collect user details
        tk.Label(details_window, text="Name:", bg="#ccf2ff", font=("Arial", 12)).pack(pady=5)
        name_entry = tk.Entry(details_window, font=("Arial", 12))
        name_entry.pack(pady=5)

        tk.Label(details_window, text="Age:", bg="#ccf2ff", font=("Arial", 12)).pack(pady=5)
        age_entry = tk.Entry(details_window, font=("Arial", 12))
        age_entry.pack(pady=5)

        tk.Label(details_window, text="Date of Journey:", bg="#ccf2ff", font=("Arial", 12)).pack(pady=5)
        date_entry = DateEntry(details_window, font=("Arial", 12))
        date_entry.pack(pady=5)

        def proceed_to_payment():
            name = name_entry.get()
            age = age_entry.get()
            journey_date = date_entry.get_date()

            if not name or not age:
                messagebox.showerror("Error", "Please fill all details!")
                return

            # Close the passenger details window and open payment window
            details_window.destroy()
            self.enter_payment_details(train_name, coach, seat, name, age, journey_date)

        tk.Button(
            details_window,
            text="Proceed to Payment",
            bg="#3399ff",
            fg="white",
            font=("Arial", 12, "bold"),
            command=proceed_to_payment
        ).pack(pady=20)

    def enter_payment_details(self, train_name, coach, seat, name, age, journey_date):
        """Enter payment details for booking"""
        payment_window = tk.Toplevel(self.root)
        payment_window.title("Payment Details")
        payment_window.geometry("500x500")
        payment_window.configure(bg="#ccf2ff")

        tk.Label(
            payment_window,
            text=f"Enter Payment Details to book {seat} in Coach {coach} of {train_name}",
            font=("Arial", 16, "bold"),
            bg="#ccf2ff",
            fg="#333399"
        ).pack(pady=20)

        # Collect payment details
        tk.Label(payment_window, text="Card Number:", bg="#ccf2ff", font=("Arial", 12)).pack(pady=5)
        card_number_entry = tk.Entry(payment_window, font=("Arial", 12))
        card_number_entry.pack(pady=5)

        tk.Label(payment_window, text="Expiry Date (MM/YY):", bg="#ccf2ff", font=("Arial", 12)).pack(pady=5)
        expiry_date_entry = tk.Entry(payment_window, font=("Arial", 12))
        expiry_date_entry.pack(pady=5)

        tk.Label(payment_window, text="CVV:", bg="#ccf2ff", font=("Arial", 12)).pack(pady=5)
        cvv_entry = tk.Entry(payment_window, show="*", font=("Arial", 12))
        cvv_entry.pack(pady=5)

        def finalize_payment():
            card_number = card_number_entry.get()
            expiry_date = expiry_date_entry.get()
            cvv = cvv_entry.get()

            if not card_number or not expiry_date or not cvv:
                messagebox.showerror("Error", "Please fill all payment details!")
                return

            # Store booking data in database
            self.cursor.execute("""
                INSERT INTO bookings (name, age, date, train, coach, seat, payment_status)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (name, age, str(journey_date), train_name, coach, seat, "Paid"))

            self.conn.commit()
            messagebox.showinfo("Success", f"Seat {seat} in Coach {coach} of {train_name} has been successfully booked!")

            self.fetch_booking_history()  # Refresh booking history tab
            payment_window.destroy()

        tk.Button(
            payment_window,
            text="Confirm Payment",
            bg="#3399ff",
            fg="white",
            font=("Arial", 12, "bold"),
            command=finalize_payment
        ).pack(pady=20)

