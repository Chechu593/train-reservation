import tkinter as tk
from tkinter import messagebox
import sqlite3  # SQLite library for database handling
from home_page import home_page  # Import home page correctly

# Function to setup the database (for storing user credentials)
def setup_database():
    """Creates a database to store user credentials."""
    conn = sqlite3.connect('users.db')  # Connect to SQLite database (or create it if it doesn't exist)
    cursor = conn.cursor()

    # Create a users table if it doesn't exist (including email and phone)
    cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT,
            email TEXT,
            phone_number TEXT
        )
    ''')
    conn.commit()  # Commit the changes
    conn.close()   # Close the connection

# Function to handle login
def login():
    username = entry_username.get()  # Get the username input by the user
    password = entry_password.get()  # Get the password input by the user

    # Connect to the database
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    # Check if the username and password match the ones in the database
    cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
    user = cursor.fetchone()  # Fetch the user record if found

    if user:
        messagebox.showinfo("Login", "Login successful")
        root.destroy()  # Close the login window
        home_page(username)  # Pass the username to the home page function
    else:
        messagebox.showerror("Login", "Invalid username or password")  # Show error if login fails

    conn.close()  # Close the connection after query

# Function to handle registration
def register():
    register_window = tk.Toplevel()  # Create a new window for registration
    register_window.title("Register")
    register_window.geometry("400x400")  # Adjusted size for the new fields
    register_window.configure(bg="lightgreen")  # Set background color for the registration window

    # Styling the registration window elements
    tk.Label(register_window, text="Username:", font=("Arial", 12), bg="lightgreen").pack(pady=10)
    register_username = tk.Entry(register_window, font=("Arial", 12))
    register_username.pack(pady=5)

    tk.Label(register_window, text="Password:", font=("Arial", 12), bg="lightgreen").pack(pady=10)
    register_password = tk.Entry(register_window, show="*", font=("Arial", 12))  # Masked password entry
    register_password.pack(pady=5)

    tk.Label(register_window, text="Email:", font=("Arial", 12), bg="lightgreen").pack(pady=10)
    register_email = tk.Entry(register_window, font=("Arial", 12))
    register_email.pack(pady=5)

    tk.Label(register_window, text="Phone Number:", font=("Arial", 12), bg="lightgreen").pack(pady=10)
    register_phone = tk.Entry(register_window, font=("Arial", 12))
    register_phone.pack(pady=5)

    def submit_registration():
        new_username = register_username.get()
        new_password = register_password.get()
        new_email = register_email.get()
        new_phone = register_phone.get()

        # Connect to the database
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()

        # Check if the username already exists in the database
        cursor.execute("SELECT * FROM users WHERE username = ?", (new_username,))
        existing_user = cursor.fetchone()

        if existing_user:
            messagebox.showerror("Registration", "Username already exists")
        else:
            # Insert the new user into the database with email and phone number
            cursor.execute("INSERT INTO users (username, password, email, phone_number) VALUES (?, ?, ?, ?)", 
                           (new_username, new_password, new_email, new_phone))
            conn.commit()  # Commit the changes
            messagebox.showinfo("Registration", "Registration successful")
            register_window.destroy()  # Close the registration window

        conn.close()  # Close the connection after operation

    # Create a register button
    register_button = tk.Button(register_window, text="Register", command=submit_registration, font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", relief="raised", bd=3)
    register_button.pack(pady=20)

# Function for the login page
def login_page():
    global root, entry_username, entry_password  # Declare root and entries as global variables
    root = tk.Tk()  # Initialize the Tkinter window (main window)
    root.title("Login Page")
    root.geometry("800x600")  # Set window size
    root.configure(bg="lightgreen")  # Set background color for the login page

    # Title label (Overlayed on top of the window)
    tk.Label(root, text="Login", font=("Arial", 18, "bold"), fg="black", bg="lightgreen").pack(pady=20)

    # Create labels and entry widgets for username and password (Overlayed on the image)
    tk.Label(root, text="Username:", font=("Arial", 12), bg="lightgreen").pack(pady=10)
    entry_username = tk.Entry(root, font=("Arial", 12))
    entry_username.pack(pady=5)

    tk.Label(root, text="Password:", font=("Arial", 12), bg="lightgreen").pack(pady=10)
    entry_password = tk.Entry(root, show="*", font=("Arial", 12))  # Masked password entry
    entry_password.pack(pady=5)

    # Create a frame for buttons (to align them side by side)
    button_frame = tk.Frame(root, bg="lightgreen")
    button_frame.pack(pady=20)

    # Create login button
    login_button = tk.Button(button_frame, text="Login", command=login, font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", relief="raised", bd=3)
    login_button.pack(side="left", padx=10)

    # Create register button
    register_button = tk.Button(button_frame, text="SIGN UP", command=register, font=("Arial", 12, "bold"), bg="#2196F3", fg="white", relief="raised", bd=3)
    register_button.pack(side="left", padx=10)

    # Run the Tkinter event loop for the login page
    root.mainloop()

# Set up the database before starting the login page
setup_database()  # Setup the database before starting the login page
login_page()