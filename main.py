import customtkinter as ctk
import sqlite3
import hashlib
from rsa_utils import generate_keys
from aes_utils import encrypt_data
from dashboard.dashboard import open_dashboard

# ---------------- UI SETUP ----------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Secure E-Learning System")
app.geometry("500x500")

# ---------------- TITLE ----------------
title = ctk.CTkLabel(app, text="🔐 SecureLearn Platform", font=("Arial", 20, "bold"))
title.pack(pady=20)

# ---------------- TABS ----------------
tabview = ctk.CTkTabview(app)
tabview.pack(pady=20, padx=20, fill="both", expand=True)

tabview.add("Login")
tabview.add("Register")
def create_table():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password_hash TEXT,
        role TEXT,
        public_key TEXT,
        private_key TEXT
    )
    ''')

    conn.commit()
    conn.close()

# Call this function when app starts
create_table()

# ================= LOGIN =================
login_tab = tabview.tab("Login")

login_user = ctk.CTkEntry(login_tab, placeholder_text="Username")
login_user.pack(pady=10)

login_pass = ctk.CTkEntry(login_tab, placeholder_text="Password", show="*")
login_pass.pack(pady=10)

def login():
    username = login_user.get()
    password = login_pass.get()

    password_hash = hashlib.sha256(password.encode()).hexdigest()

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("SELECT password_hash, role FROM users WHERE username=?", (username,))
    result = cursor.fetchone()
    conn.close()

    if result:
        db_hash, role_val = result
        if db_hash == password_hash:
            status.configure(text="✅ Login Successful!", text_color="green")
            open_dashboard(role_val, username)
        else:
            status.configure(text="❌ Wrong Password", text_color="red")
    else:
        status.configure(text="❌ User not found", text_color="red")

login_btn = ctk.CTkButton(login_tab, text="🔐 Login Securely", command=login)
login_btn.pack(pady=20)

# ================= REGISTER =================
register_tab = tabview.tab("Register")

reg_user = ctk.CTkEntry(register_tab, placeholder_text="Username")
reg_user.pack(pady=10)

reg_pass = ctk.CTkEntry(register_tab, placeholder_text="Password", show="*")
reg_pass.pack(pady=10)

role = ctk.CTkOptionMenu(register_tab, values=["Student", "Instructor", "Admin"])
role.pack(pady=10)

def register():
    username = reg_user.get()
    password = reg_pass.get()
    user_role = role.get()

    password_hash = hashlib.sha256(password.encode()).hexdigest()

    # RSA KEY GENERATION
    private_key, public_key = generate_keys()

    # AES ENCRYPTION
    sample_data = "Sensitive Learning Content"
    key, iv, encrypted = encrypt_data(sample_data)
    print("🔒 Encrypted Data:", encrypted)

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    try:
        cursor.execute('''
        INSERT INTO users(username, password_hash, role, public_key, private_key)
        VALUES (?, ?, ?, ?, ?)
        ''', (username, password_hash, user_role, public_key, private_key))

        conn.commit()
        status.configure(text=f"✅ {username} Registered Successfully!", text_color="green")

    except sqlite3.IntegrityError:
        status.configure(text="❌ Username already exists", text_color="red")

    conn.close()

register_btn = ctk.CTkButton(register_tab, text="📝 Register Securely", command=register)
register_btn.pack(pady=20)

# ---------------- STATUS ----------------
status = ctk.CTkLabel(app, text="🟢 Secure Connection Active", text_color="green")
status.pack(pady=10)

# ---------------- RUN APP ----------------
app.mainloop()
