import customtkinter as ctk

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
            wn = (freq * 1e7) / C  # GHz to cm^-1
            wavelength_var.set(f"{wl:.4f}")
            wavenumber_var.set(f"{wn:.4f}")
        elif event.widget == wavenumber_entry:
            wn = float(wavenumber_var.get())
            wl = 1e7 / wn  # cm^-1 to nm
            freq = wn * C * 1e-7  # cm^-1 to GHz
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
                wn = (freq * 1e7) / C  # GHz to cm^-1
                wavelength_var.set(f"{wl:.4f}")
                wavenumber_var.set(f"{wn:.4f}")
            elif wavenumber_var.get():
                wn = float(wavenumber_var.get())
                wl = 1e7 / wn  # cm^-1 to nm
                freq = wn * C * 1e-7  # cm^-1 to GHz
                wavelength_var.set(f"{wl:.4f}")
                frequency_var.set(f"{freq:.4f}")
        except ValueError:
            pass


def clear_fields():
    wavelength_var.set("")
    frequency_var.set("")
    wavenumber_var.set("")


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

root = ctk.CTk()
root.title("Energy Unit Converter")
root.geometry("400x250")

mainframe = ctk.CTkFrame(root, corner_radius=12)
mainframe.pack(padx=24, pady=24, fill="both", expand=True)

wavelength_var = ctk.StringVar()
frequency_var = ctk.StringVar()
wavenumber_var = ctk.StringVar()

# Wavelength
wavelength_label = ctk.CTkLabel(
    mainframe, text="Wavelength (nm):", font=("Segoe UI", 14)
)
wavelength_label.grid(row=0, column=0, sticky="e", pady=8, padx=8)
wavelength_entry = ctk.CTkEntry(
    mainframe, textvariable=wavelength_var, width=180, font=("Segoe UI", 14)
)
wavelength_entry.grid(row=0, column=1, pady=8, padx=8)
wavelength_entry.bind("<Return>", lambda e: update_fields())

# Frequency
frequency_label = ctk.CTkLabel(
    mainframe, text="Frequency (GHz):", font=("Segoe UI", 14)
)
frequency_label.grid(row=1, column=0, sticky="e", pady=8, padx=8)
frequency_entry = ctk.CTkEntry(
    mainframe, textvariable=frequency_var, width=180, font=("Segoe UI", 14)
)
frequency_entry.grid(row=1, column=1, pady=8, padx=8)
frequency_entry.bind("<Return>", lambda e: update_fields())

# Wavenumber
wavenumber_label = ctk.CTkLabel(
    mainframe, text="Wavenumber (cm⁻¹):", font=("Segoe UI", 14)
)
wavenumber_label.grid(row=2, column=0, sticky="e", pady=8, padx=8)
wavenumber_entry = ctk.CTkEntry(
    mainframe, textvariable=wavenumber_var, width=180, font=("Segoe UI", 14)
)
wavenumber_entry.grid(row=2, column=1, pady=8, padx=8)
wavenumber_entry.bind("<Return>", lambda e: update_fields())

# Convert Button
convert_btn = ctk.CTkButton(mainframe, text="Convert", command=update_fields, width=120)
convert_btn.grid(row=3, column=0, pady=16, padx=8, sticky="ew")

# Clear All Button
clear_btn = ctk.CTkButton(mainframe, text="Clear All", command=clear_fields, width=120)
clear_btn.grid(row=3, column=1, pady=16, padx=8, sticky="ew")

root.mainloop()
