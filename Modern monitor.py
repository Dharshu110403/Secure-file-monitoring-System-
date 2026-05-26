 import os
import time
import threading
import smtplib
import customtkinter as ctk

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler



FOLDER_TO_WATCH = r"C:\Users\Admin\Desktop\vin project"

sender_email = "kuttydharshini2003@gmail.com"
sender_password = "ygkewydiczyclkcl"

receiver_email = "dharsh11kanagaraj@gmail.com"


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


def send_email(subject, message):

    try:

        server = smtplib.SMTP("smtp.gmail.com", 587)

        server.starttls()

        server.login(sender_email, sender_password)

        body = f"Subject:{subject}\n\n{message}"

        server.sendmail(
            sender_email,
            receiver_email,
            body
        )

        server.quit()

    except Exception as e:

        log_box.insert("end", f"Email Error: {e}\n")


class MyHandler(FileSystemEventHandler):

    def on_created(self, event):

        if not event.is_directory:

            file_name = os.path.basename(event.src_path)

            log = f"[+] New File Added : {file_name}"

            log_box.insert("end", log + "\n")

            send_email(
                "File Added Alert",
                log
            )


    def on_deleted(self, event):

        if not event.is_directory:

            file_name = os.path.basename(event.src_path)

            log = f"[-] File Deleted : {file_name}"

            log_box.insert("end", log + "\n")

            send_email(
                "File Deleted Alert",
                log
            )


observer = None


def start_monitor():

    global observer

    event_handler = MyHandler()

    observer = Observer()

    observer.schedule(
        event_handler,
        FOLDER_TO_WATCH,
        recursive=False
    )

    observer.start()

    log_box.insert("end", "\nMonitoring Started...\n\n")


def stop_monitor():

    global observer

    if observer:

        observer.stop()

        observer.join()

        log_box.insert("end", "\nMonitoring Stopped...\n\n")



def run_monitor():

    thread = threading.Thread(
        target=start_monitor
    )

    thread.daemon = True

    thread.start()



app = ctk.CTk()

app.geometry("850x550")

app.title("Cyber File Monitoring System")


title = ctk.CTkLabel(
    app,
    text="SECURE FILE MONITORING SYSTEM",
    font=("Arial", 28, "bold")
)

title.pack(pady=20)


button_frame = ctk.CTkFrame(app)

button_frame.pack(pady=10)


start_btn = ctk.CTkButton(
    button_frame,
    text="START MONITORING",
    command=run_monitor,
    width=220,
    height=45,
    font=("Arial", 16, "bold")
)

start_btn.grid(row=0, column=0, padx=20, pady=10)


stop_btn = ctk.CTkButton(
    button_frame,
    text="STOP MONITORING",
    command=stop_monitor,
    width=220,
    height=45,
    font=("Arial", 16, "bold"),
    fg_color="red",
    hover_color="darkred"
)

stop_btn.grid(row=0, column=1, padx=20, pady=10)


log_box = ctk.CTkTextbox(
    app,
    width=760,
    height=320,
    font=("Consolas", 14)
)

log_box.pack(pady=20)



footer = ctk.CTkLabel(
    app,
    text="Real-Time File Security Monitoring",
    font=("Arial", 14)
)

footer.pack(pady=10)



def on_closing():

    global observer

    if observer:

        observer.stop()

        observer.join()

    app.destroy()


app.protocol(
    "WM_DELETE_WINDOW",
    on_closing
)

app.mainloop()