import tkinter as tk

def hitung_diskon():
    try:
        harga = float(input_harga.get())
        diskon = float(input_diskon.get())

        jml_diskon = harga * (diskon/100)
        harga_akhir = harga - jml_diskon

        label_hasil.config(text=f"Harga Akhir: Rp. {harga_akhir:.2f}")
    except ValueError:
        label_hasil.config(text="Masukkan angka yang valid!")

# window
window = tk.Tk()
window.title("Kalkulator Diskon")
window.geometry("300x250")

# label n input harga
tk.Label(window, text="harga awal:").pack()
input_harga = tk.Entry(window)
input_harga.pack()

# label n input diskon
tk.Label(window, text="diskon (%):").pack()
input_diskon = tk.Entry(window)
input_diskon.pack()

tk.Button(window, text = "hitung", command=hitung_diskon).pack(pady=10)

label_hasil = tk.Label(window, text="Harga Akhir: Rp.0.00")
label_hasil.pack()

window.mainloop()