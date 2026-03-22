import customtkinter as ctk

def open_dashboard(role, username):

    dash = ctk.CTkToplevel()
    dash.title(f"{role} Dashboard")
    dash.geometry("500x400")

    title = ctk.CTkLabel(dash, text=f"Welcome {username} ({role})", font=("Arial", 18, "bold"))
    title.pack(pady=20)

    # ---------- STUDENT ----------
    if role == "Student":
        ctk.CTkLabel(dash, text="📚 View Courses").pack(pady=10)
        ctk.CTkButton(dash, text="Open Learning Materials").pack(pady=10)

    # ---------- INSTRUCTOR ----------
    elif role == "Instructor":
        ctk.CTkLabel(dash, text="📤 Upload Content").pack(pady=10)
        ctk.CTkButton(dash, text="Upload Encrypted Files").pack(pady=10)

    # ---------- ADMIN ----------
    elif role == "Admin":
        ctk.CTkLabel(dash, text="⚙️ Admin Panel").pack(pady=10)
        ctk.CTkButton(dash, text="Manage Users").pack(pady=10)
        ctk.CTkButton(dash, text="View Logs").pack(pady=10)

    # Logout button
    ctk.CTkButton(dash, text="🚪 Logout", command=dash.destroy).pack(pady=20)
