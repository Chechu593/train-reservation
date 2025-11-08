import tkinter as tk
from booking_page import TrainReservationSystem  # Ensure this import is correct
from support_page import support_page  # Assuming this file exists

def home_page(username):  # Accept the username as an argument
    home_root = tk.Tk()  # Create the Tkinter window for the home page
    home_root.title("Home Page")
    
    # Set the window size (e.g., 800x600) and allow resizing
    home_root.geometry("800x600")  # Window size 800x600, you can adjust it as needed
    home_root.resizable(True, True)  # Allow resizing of the window

    # Set the background color of the window to light green
    home_root.configure(bg="lightgreen")  # Main background color is light green

    # Welcome message for the user with some style
    welcome_label = tk.Label(home_root, text=f"Welcome {username} to Train Ticket Reservation", font=("Helvetica", 24, "bold"), fg="black", bg="lightgreen", padx=20, pady=20)
    welcome_label.pack(pady=30)

    # Function to open the Booking Page
    def open_booking_page():
        booking_window = tk.Toplevel(home_root)  # Open the booking page in a new window
        booking_window.configure(bg="green")  # Set the background color of the booking window to green
        app = TrainReservationSystem(booking_window)  # Initialize the reservation system inside this window

    # Function to open the Support Page
    def open_support_page():
        support_window = tk.Toplevel(home_root)  # Open the support page in a new window
        support_window.configure(bg="green")  # Set the background color of the support window to green
        support_page(support_window)  # Pass the window to the support_page function

    # Frame to contain buttons side by side
    button_frame = tk.Frame(home_root, bg="lightgreen")
    button_frame.pack(pady=20)

    # Booking Button
    booking_button = tk.Button(button_frame, text="Booking Page", width=20, height=2, font=("Arial", 14, "bold"), bg="green", fg="white", relief="raised", bd=3, command=open_booking_page)
    booking_button.pack(side="left", padx=10)  # side="left" makes the button appear next to the other one

    # Support Button
    support_button = tk.Button(button_frame, text="Support & Help", width=20, height=2, font=("Arial", 14, "bold"), bg="red", fg="white", relief="raised", bd=3, command=open_support_page)
    support_button.pack(side="left", padx=10)  # side="left" keeps this button next to the booking button

    # Footer with a copyright notice (optional)
    footer_label = tk.Label(home_root, text="© 2024 Train Reservation System", font=("Arial", 10), fg="#888888", bg="green")
    footer_label.pack(side="bottom", pady=20)

    # Start the Tkinter main loop for the home page
    home_root.mainloop()
