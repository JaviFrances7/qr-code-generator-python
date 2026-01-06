import qrcode
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk

# ---------------------------
# ventana principal
# ---------------------------
ventana = tk.Tk()
ventana.title("CREADOR CODIGO QR")
ventana.configure(bg= "#f0f0f0")  # fondo gris claro
ventana.resizable(False, False)  # usuario no cambie el tamaño

# ---------------------------
# etiqueta de instrucciones usuario
# ---------------------------
etiqueta_usuario = tk.Label(
    ventana,
    text="Introduce la URL a convertir",
    font=("Arial", 16, "bold"),
    bg="#f0f0f0",
    fg="#333333"
)
etiqueta_usuario.pack(pady=20)

# ---------------------------
# entrada para que el usuario escriba la URL
# ---------------------------
entrada_usuario = tk.Entry(
    ventana,
    font=("Arial", 14),
    width=60,
    justify='center'
)
entrada_usuario.pack(pady=10, padx=20)

# ---------------------------
# etiqueta para mostrar resultado
# ---------------------------
etiqueta_resultado = tk.Label(
    ventana,
    text="",
    font=("Arial", 14),
    bg="#f0f0f0"
)
etiqueta_resultado.pack(pady=20)

# ---------------------------
# variables para mantener la imagen
# ---------------------------
imagen_qr_tk = None  # para mostrar en Tkinter
imagen_qr_original = None  # para guardar el QR

# ---------------------------
# función para generar QR
# ---------------------------
def generar_qr():
    global imagen_qr_tk, imagen_qr_original
    url = entrada_usuario.get().strip()
    
    if url == "":
        etiqueta_resultado.config(text="Por favor, introduce una URL válida.", image="")
        return

    # generar el QR
    qr = qrcode.make(url)
    imagen_qr_original = qr  # guardar para poder guardar la imagen más tarde

    # redimensionar la imagen para mostrar en la GUI
    qr = qr.resize((300, 300))

    # convertir a formato que Tkinter pueda mostrar
    imagen_qr_tk = ImageTk.PhotoImage(qr)

    # mostrar la imagen en la etiqueta
    etiqueta_resultado.config(image=imagen_qr_tk, text="")

# ---------------------------
# función para guardar QR
# ---------------------------
def guardar_qr():
    global imagen_qr_original
    if imagen_qr_original is None:
        etiqueta_resultado.config(text="Primero genera un QR antes de guardarlo.", image="")
        return

    # abrir cuadro de diálogo para guardar
    ruta = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("Archivo PNG", "*.png"), ("Todos los archivos", "*.*")]
    )

    if ruta:
        imagen_qr_original.save(ruta)
        etiqueta_resultado.config(text=f"QR guardado en: {ruta}", image="")

# ---------------------------
# botones
# ---------------------------
boton_generar = tk.Button(
    ventana,
    text="Convertir a QR",
    font=("Arial", 14, "bold"),
    bg="#4CAF50",
    fg="white",
    padx=20,
    pady=10,
    command=generar_qr
)
boton_generar.pack(pady=10)

boton_guardar = tk.Button(
    ventana,
    text="Guardar QR",
    font=("Arial", 14, "bold"),
    bg="#2196F3",
    fg="white",
    padx=20,
    pady=10,
    command=guardar_qr
)
boton_guardar.pack(pady=10)

# ---------------------------
# ejecutar ventana
# ---------------------------
ventana.mainloop()
