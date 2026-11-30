import tkinter as tk

def calculate():
    try:
        i = float(entry_i.get())
        r = float(entry_r.get())
        v = i * r
        p = v * i
        result_label.config(text=f"Voltage (V) = {v:.2f} V\nPower (P) = {p:.2f} W")
    except ValueError:
        result_label.config(text="Enter valid numbers!")

root = tk.Tk()

root.title("Ohm's Law Calculator")
root.geometry("300x220")

tk.Label(root, text="Current I (Amps):").pack(pady=4)
entry_i = tk.Entry(root)
entry_i.pack()


tk.Label(root, text="Resistance R (Ohms):").pack(pady=4)
entry_r = tk.Entry(root)
entry_r.pack()


tk.Button(root, text="Calculate", command=calculate).pack(pady=10)
result_label = tk.Label(root, text="Voltage (V) = -\nPower (P) = -", font=("Arial", 10, "bold"))
result_label.pack(pady=5)

root.mainloop()