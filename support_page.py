import tkinter as tk
from tkinter import messagebox, simpledialog

def support_page(support_window):
    # Reuse the passed window for support page
    support_root = support_window
    support_root.title("Support & Help")
    support_root.geometry("600x500")  # Adjust window size
    support_root.configure(bg="#f0f8ff")  # Set background color

    # Title Label
    title_label = tk.Label(support_root, text="Support & Help", font=("Helvetica", 16, "bold"), fg="#3333ff", bg="#f0f8ff")
    title_label.pack(pady=20)

    # Description Label
    description_label = tk.Label(support_root, text="For any assistance, contact us at: support@train.com", font=("Arial", 12), fg="#555555", bg="#f0f8ff")
    description_label.pack(pady=10)

    # FAQs Section
    faq_title = tk.Label(support_root, text="Frequently Asked Questions", font=("Arial", 14, "bold"), fg="#3333ff", bg="#f0f8ff")
    faq_title.pack(pady=10)

    # List of FAQs with their answers
    faqs_and_answers = {
        "How do I book a train ticket?": "To book a train ticket, go to the 'Book Tickets' section, select your train, date, and seat preference, and proceed to payment.",
        "What should I do if my train is delayed?": "If your train is delayed, check the 'Train Status' section for updates, and you'll be notified about further actions.",
        "How do I request a refund?": "To request a refund, visit the 'Refunds' page, select your booking, and follow the steps to submit a refund request.",
        "How can I check my booking status?": "You can check your booking status in the 'My Bookings' section after logging into your account.",
    }

    def toggle_answer(faq, answer_label, arrow_label):
        """Toggles visibility of the answer and updates the arrow."""
        if answer_label.winfo_ismapped():  # If the answer is visible
            answer_label.pack_forget()  # Hide the answer
            arrow_label.config(text="→")  # Change arrow to right
        else:
            answer_label.pack(pady=5, padx=40, fill="x")  # Show the answer
            arrow_label.config(text="↓")  # Change arrow to down

    # Frame to hold the FAQ questions and answers with a scrollable canvas
    canvas = tk.Canvas(support_root, bg="#f0f8ff")
    canvas.pack(fill=tk.BOTH, expand=True)

    scrollbar = tk.Scrollbar(canvas, orient="vertical", command=canvas.yview)
    scrollbar.pack(side=tk.RIGHT, fill="y")

    canvas.configure(yscrollcommand=scrollbar.set)

    faq_frame = tk.Frame(canvas, bg="#f0f8ff")
    canvas.create_window((0, 0), window=faq_frame, anchor="nw")

    # Add FAQ buttons to the frame
    for faq in faqs_and_answers:
        faq_frame_inner = tk.Frame(faq_frame, bg="#f0f8ff")
        
        # Add an arrow label to represent the toggle state
        arrow_label = tk.Label(faq_frame_inner, text="→", font=("Arial", 12), fg="#3333ff", bg="#f0f8ff")
        arrow_label.pack(side="left", padx=10)
        
        question_button = tk.Button(faq_frame_inner, text=faq, font=("Arial", 10), fg="#444444", bg="#f0f8ff", anchor="w", relief="flat")
        question_button.pack(side="left", padx=10, pady=5, fill="x")

        # Create a label for the answer (initially hidden)
        answer_label = tk.Label(faq_frame_inner, text=faqs_and_answers[faq], font=("Arial", 10), fg="#444444", bg="#f0f8ff", anchor="w", relief="flat")
        
        # Add the functionality to toggle the answer
        question_button.config(command=lambda f=faq, a_label=answer_label, arrow=arrow_label: toggle_answer(f, a_label, arrow))

        faq_frame_inner.pack(pady=5, padx=20, fill="x")

    faq_frame.update_idletasks()
    canvas.config(scrollregion=canvas.bbox("all"))

    # Feedback Form
    def collect_feedback():
        feedback = simpledialog.askstring("Feedback", "Please share your feedback or suggestion:")
        if feedback:
            messagebox.showinfo("Thank You", "Thank you for your feedback!")

    feedback_button = tk.Button(support_root, text="Give Feedback", font=("Arial", 12), bg="#ff6347", fg="white", relief="raised", bd=3, command=collect_feedback)
    feedback_button.pack(pady=10)

    # Close Button
    close_button = tk.Button(support_root, text="Close", font=("Arial", 12, "bold"), bg="#ff6347", fg="white", relief="raised", bd=3, command=support_root.destroy)
    close_button.pack(pady=10)

    # Footer Label
    footer_label = tk.Label(support_root, text="© 2024 Train Reservation System", font=("Arial", 10), fg="#888888", bg="#f0f8ff")
    footer_label.pack(side="bottom", pady=20)

    support_root.mainloop()

# Create the main window and pass it to the support page
root = tk.Tk()
support_page(root)
