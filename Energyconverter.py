import tkinter as tk
from tkinter import ttk

# Constants
C = 299792458  # Speed of light in m/s


def update_fields(event=None):
    # Use the input field which currently has focus
    if event and event.widget:
        if event.widget == wavelength_entry:
            wl = float(wavelength_var.get())
            freq = C / (wl)  # nm to m
            wn = 1e7 / wl  # nm to cm^-1
            frequency_var.set(f"{freq:.4f}")
            wavenumber_var.set(f"{wn:.4f}")
        elif event.widget == frequency_entry:
            freq = float(frequency_var.get())
            wl = C / freq
            wn = (freq * 1e7) / C  # Hz to cm^-1
            wavelength_var.set(f"{wl:.4f}")
            wavenumber_var.set(f"{wn:.4f}")
        elif event.widget == wavenumber_entry:
            wn = float(wavenumber_var.get())
            wl = 1e7 / wn  # cm^-1 to nm
            freq = wn * C * 1e-7  # cm^-1 to Hz
            wavelength_var.set(f"{wl:.4f}")
            frequency_var.set(f"{freq:.4f}")
    else:
        try:
            if wavelength_var.get():
                wl = float(wavelength_var.get())
                freq = C / (wl)  # nm to m
                wn = 1e7 / wl  # nm to cm^-1
                frequency_var.set(f"{freq:.4f}")
                wavenumber_var.set(f"{wn:.4f}")
            elif frequency_var.get():
                freq = float(frequency_var.get())
                wl = C / freq
                wn = (freq * 1e7) / C  # Hz to cm^-1
                wavelength_var.set(f"{wl:.4f}")
                wavenumber_var.set(f"{wn:.4f}")
            elif wavenumber_var.get():
                wn = float(wavenumber_var.get())
                wl = 1e7 / wn  # cm^-1 to nm
                freq = wn * C * 1e-7  # cm^-1 to Hz
                wavelength_var.set(f"{wl:.4f}")
                frequency_var.set(f"{freq:.4f}")
        except ValueError:
            pass


def clear_fields():
    wavelength_var.set("")
    frequency_var.set("")
    wavenumber_var.set("")


root = tk.Tk()
root.title("Energy Unit Converter")

# Set a good theme
style = ttk.Style(root)
style.theme_use("clam")
root.configure(bg="#23272e")
style.configure("TFrame", background="#23272e")
style.configure(
    "TLabel", background="#23272e", foreground="#e1e1e6", font=("Segoe UI", 11)
)
style.configure(
    "TEntry", fieldbackground="#2c313c", foreground="#e1e1e6", font=("Segoe UI", 11)
)
style.configure(
    "TButton", background="#3b4252", foreground="#e1e1e6", font=("Segoe UI", 11, "bold")
)

mainframe = ttk.Frame(root, padding="16")
mainframe.grid(row=0, column=0, sticky="NSEW")

wavelength_var = tk.StringVar()
frequency_var = tk.StringVar()
wavenumber_var = tk.StringVar()

# Wavelength
ttk.Label(mainframe, text="Wavelength (nm):").grid(row=0, column=0, sticky="E", pady=6)
wavelength_entry = ttk.Entry(mainframe, textvariable=wavelength_var, width=22)
wavelength_entry.grid(row=0, column=1, pady=6)
wavelength_entry.bind("<Return>", update_fields)

# Frequency
ttk.Label(mainframe, text="Frequency (GHz):").grid(row=1, column=0, sticky="E", pady=6)
frequency_entry = ttk.Entry(mainframe, textvariable=frequency_var, width=22)
frequency_entry.grid(row=1, column=1, pady=6)
frequency_entry.bind("<Return>", update_fields)

# Wavenumber
ttk.Label(mainframe, text="Wavenumber (cm⁻¹):").grid(
    row=2, column=0, sticky="E", pady=6
)
wavenumber_entry = ttk.Entry(mainframe, textvariable=wavenumber_var, width=22)
wavenumber_entry.grid(row=2, column=1, pady=6)
wavenumber_entry.bind("<Return>", update_fields)

# Convert Button
convert_btn = ttk.Button(mainframe, text="Convert", command=update_fields)
convert_btn.grid(row=3, column=0, pady=14, sticky="EW")

# Clear All Button
clear_btn = ttk.Button(mainframe, text="Clear All", command=clear_fields)
clear_btn.grid(row=3, column=1, pady=14, sticky="EW")

root.mainloop()
