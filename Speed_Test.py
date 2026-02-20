import speedtest
import tkinter as tk
from tkinter import ttk
import threading

def check_internet_speed():
    st = speedtest.Speedtest()
    st.get_best_server()

    download = st.download() / 1_000_000
    upload = st.upload() / 1_000_000
    ping = st.results.ping

    return {
        'Download': round(download, 2),
        'Upload': round(upload, 2),
        'Ping': round(ping, 2)
    }

def run_speedtest(result_labels, status_label, progress, root):
    try:
        speed = check_internet_speed()

        root.after(0, lambda: result_labels["Download"].config(text=f"{speed['Download']} Mbps"))
        root.after(0, lambda: result_labels["Upload"].config(text=f"{speed['Upload']} Mbps"))
        root.after(0, lambda: result_labels["Ping"].config(text=f"{speed['Ping']} ms"))

        root.after(0, lambda: status_label.config(text="Test completed successfully"))

    except Exception:
        root.after(0, lambda: status_label.config(text="Speed test failed"))
        for key in result_labels:
            root.after(0, lambda k=key: result_labels[k].config(text="—"))

    def finish_progress():
        progress.stop()
        progress.config(mode="determinate", maximum=100, value=100)

    root.after(0, finish_progress)

def start_test(result_labels, status_label, progress, root):
    # Reset UI
    status_label.config(text="Testing internet speed… please wait")

    for key in result_labels:
        result_labels[key].config(text="Testing…")

    progress.config(mode="indeterminate", value=0)
    progress.start(10)

    threading.Thread(
        target=run_speedtest,
        args=(result_labels, status_label, progress, root),
        daemon=True
    ).start()

def show_gui():
    root = tk.Tk()
    root.title("Internet Speed Test")
    root.geometry("380x350")
    root.resizable(False, False)
    root.configure(bg="#f4f6f8")

    title = tk.Label(
        root,
        text="Internet Speed Test",
        font=("Segoe UI", 16, "bold"),
        bg="#f4f6f8"
    )
    title.pack(pady=(15, 5))

    status_label = tk.Label(
        root,
        text="Testing internet speed… please wait",
        font=("Segoe UI", 10),
        bg="#f4f6f8",
        fg="#555"
    )
    status_label.pack()

    progress = ttk.Progressbar(root)
    progress.pack(pady=8, padx=30, fill="x")

    frame = tk.Frame(root, bg="white", bd=1, relief="solid")
    frame.pack(padx=20, pady=10, fill="both", expand=True)

    labels = {}
    for i, text in enumerate(["Download", "Upload", "Ping"]):
        tk.Label(frame, text=f"{text} Speed", font=("Segoe UI", 11), bg="white") \
            .grid(row=i, column=0, sticky="w", padx=15, pady=8)

        value = tk.Label(frame, text="Testing…", font=("Segoe UI", 11), bg="white")
        value.grid(row=i, column=1, sticky="e", padx=15)

        labels[text] = value

    button_frame = tk.Frame(root, bg="#f4f6f8")
    button_frame.pack(pady=10)
    
    style = ttk.Style()
    style.theme_use("default")

    style.configure(
    "Large.TButton",
    font=("Segoe UI", 11, "bold"),
    padding=(18, 8)  # (horizontal, vertical)
    )


    ttk.Button(
        button_frame,
        text="Retest",
        command=lambda: start_test(labels, status_label, progress, root),
        style="Large.TButton"
    ).pack(side="left", padx=8)

    ttk.Button(
        button_frame,
        text="Close",
        style="Large.TButton",
        command=root.destroy
    ).pack(side="left", padx=8)

    # Initial test on startup
    start_test(labels, status_label, progress, root)

    root.mainloop()

if __name__ == "__main__":
    show_gui()