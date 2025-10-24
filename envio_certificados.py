import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import tkinter as tk
from tkinter import filedialog, messagebox, ttk, simpledialog
import threading
from datetime import datetime

# CONFIGURACIÓN DEL CORREO
GMAIL_USER = "nestorsena47@gmail.com"
GMAIL_PASSWORD = "gdpk zrqj ndsh wrur"
GMAIL_SMTP = "smtp.gmail.com"
GMAIL_PORT = 587

class EnvioCertificados:
    def __init__(self, root):
        self.root = root
        self.root.title("HAPPY-KQ - SISTEMA RÁPIDO")
        self.root.geometry("900x700")
        self.root.configure(bg='#1a1a2e')
        
        # RUTA PERMANENTE
        self.carpeta_certificados = r"C:\Users\N.A\Desktop\Base -certi.Happy-Kq"
        self.verificar_carpeta()
        
        self.archivo_seleccionado = None
        self.crear_interfaz()
        self.actualizar_lista_archivos()
        self.centrar_ventana()
        
    def centrar_ventana(self):
        """Centrar la ventana en la pantalla"""
        self.root.update_idletasks()
        ancho = 900
        alto = 700
        x = (self.root.winfo_screenwidth() // 2) - (ancho // 2)
        y = (self.root.winfo_screenheight() // 2) - (alto // 2)
        self.root.geometry(f"{ancho}x{alto}+{x}+{y}")
    
    def verificar_carpeta(self):
        try:
            if not os.path.exists(self.carpeta_certificados):
                os.makedirs(self.carpeta_certificados)
                print("Carpeta creada:", self.carpeta_certificados)
        except Exception as e:
            print("Error creando carpeta:", e)
    
    def crear_interfaz(self):
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#1a1a2e')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Título
        titulo = tk.Label(main_frame, 
                         text="🚀 HAPPY-KQ - ENVÍO RÁPIDO",
                         font=('Arial', 18, 'bold'),
                         fg='#00ffff',
                         bg='#1a1a2e')
        titulo.pack(pady=(0, 10))
        
        # Frame de datos
        data_frame = tk.LabelFrame(main_frame, 
                                  text="INFORMACIÓN DE ENVÍO",
                                  font=('Arial', 11, 'bold'),
                                  bg='#16213e',
                                  fg='#00ffff',
                                  padx=15,
                                  pady=15)
        data_frame.pack(fill='x', pady=10)
        
        # Campo correo destino
        tk.Label(data_frame, 
                text="📧 Correo Destino:",
                font=('Arial', 10, 'bold'),
                bg='#16213e',
                fg='white').grid(row=0, column=0, sticky='w', pady=8)
        
        self.correo_entry = tk.Entry(data_frame, 
                                    width=40,
                                    font=('Arial', 10))
        self.correo_entry.grid(row=0, column=1, pady=8, padx=10, sticky='w')
        
        # Campo nombre
        tk.Label(data_frame, 
                text="👤 Nombre:",
                font=('Arial', 10, 'bold'),
                bg='#16213e',
                fg='white').grid(row=1, column=0, sticky='w', pady=8)
        
        self.nombre_entry = tk.Entry(data_frame, 
                                    width=40,
                                    font=('Arial', 10))
        self.nombre_entry.grid(row=1, column=1, pady=8, padx=10, sticky='w')
        
        # Label archivo seleccionado
        archivo_frame = tk.Frame(data_frame, bg='#16213e')
        archivo_frame.grid(row=2, column=0, columnspan=2, pady=10, sticky='w')
        
        self.archivo_label = tk.Label(archivo_frame,
                                     text="📄 Ningún archivo seleccionado",
                                     font=('Arial', 9, 'bold'),
                                     fg='#f39c12',
                                     bg='#16213e')
        self.archivo_label.pack(anchor='w')
        
        # Frame de lista de archivos
        lista_frame = tk.LabelFrame(main_frame, 
                                   text="ARCHIVOS DISPONIBLES (PDF, IMÁGENES, CERTIFICADOS)",
                                   font=('Arial', 11, 'bold'),
                                   bg='#16213e',
                                   fg='#00ffff',
                                   padx=15,
                                   pady=15)
        lista_frame.pack(fill='both', expand=True, pady=10)
        
        # Botones de control
        control_frame = tk.Frame(lista_frame, bg='#16213e')
        control_frame.pack(fill='x', pady=(0, 10))
        
        self.btn_refrescar = tk.Button(control_frame,
                                      text="🔄 REFRESCAR",
                                      font=('Arial', 9, 'bold'),
                                      bg='#3498db',
                                      fg='white',
                                      command=self.actualizar_lista_archivos)
        self.btn_refrescar.pack(side='left', padx=(0, 10))
        
        self.btn_abrir_carpeta = tk.Button(control_frame,
                                          text="📂 ABRIR CARPETA",
                                          font=('Arial', 9, 'bold'),
                                          bg='#9b59b6',
                                          fg='white',
                                          command=self.abrir_carpeta_certificados)
        self.btn_abrir_carpeta.pack(side='left')
        
        # Lista de archivos
        list_container = tk.Frame(lista_frame, bg='#16213e')
        list_container.pack(fill='both', expand=True)
        
        scrollbar = tk.Scrollbar(list_container)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.lista_archivos_widget = tk.Listbox(list_container,
                                               yscrollcommand=scrollbar.set,
                                               font=('Arial', 10),
                                               bg='#0f3460',
                                               fg='white',
                                               selectbackground='#3498db',
                                               height=10)
        self.lista_archivos_widget.pack(fill='both', expand=True)
        self.lista_archivos_widget.bind('<<ListboxSelect>>', self.archivo_seleccionado_lista)
        
        scrollbar.config(command=self.lista_archivos_widget.yview)
        
        # Botones de envío
        btn_envio_frame = tk.Frame(main_frame, bg='#1a1a2e')
        btn_envio_frame.pack(pady=20)
        
        self.btn_enviar = tk.Button(btn_envio_frame,
                                   text="🚀 ENVIAR RÁPIDO",
                                   font=('Arial', 12, 'bold'),
                                   bg='#27ae60',
                                   fg='white',
                                   width=20,
                                   command=self.enviar_correo)
        self.btn_enviar.pack(pady=5)
        
        self.btn_envio_masivo = tk.Button(btn_envio_frame,
                                         text="📧 ENVÍO MÚLTIPLE RÁPIDO",
                                         font=('Arial', 10, 'bold'),
                                         bg='#e67e22',
                                         fg='white',
                                         width=20,
                                         command=self.preparar_envio_masivo)
        self.btn_envio_masivo.pack(pady=5)
        
        # Área de estado
        estado_frame = tk.Frame(main_frame, bg='#1a1a2e')
        estado_frame.pack(fill='x', pady=10)
        
        self.estado_label = tk.Label(estado_frame,
                                    text="✅ SISTEMA LISTO - SELECCIONA UN ARCHIVO",
                                    font=('Arial', 10, 'bold'),
                                    fg='#27ae60',
                                    bg='#1a1a2e')
        self.estado_label.pack()
        
        self.progress = ttk.Progressbar(estado_frame, 
                                       mode='determinate')
        self.progress.pack(fill='x', pady=5)
        
        # Botón limpiar
        self.btn_limpiar = tk.Button(main_frame,
                                    text="🔄 LIMPIAR CAMPOS",
                                    font=('Arial', 8),
                                    bg='#e74c3c',
                                    fg='white',
                                    command=self.limpiar_campos)
        self.btn_limpiar.pack(pady=5)
    
    def actualizar_lista_archivos(self):
        """Actualizar lista de archivos"""
        try:
            self.lista_archivos_widget.delete(0, tk.END)
            if os.path.exists(self.carpeta_certificados):
                archivos = [f for f in os.listdir(self.carpeta_certificados) 
                           if os.path.isfile(os.path.join(self.carpeta_certificados, f))]
                archivos.sort()
                for archivo in archivos:
                    self.lista_archivos_widget.insert(tk.END, archivo)
            
            self.estado_label.config(text="✅ LISTA ACTUALIZADA - SELECCIONA ARCHIVO", fg='#27ae60')
        except Exception as e:
            self.estado_label.config(text="❌ ERROR ACTUALIZANDO LISTA", fg='#e74c3c')
    
    def archivo_seleccionado_lista(self, event):
        """Selección de archivo desde la lista"""
        try:
            seleccion = self.lista_archivos_widget.curselection()
            if seleccion:
                archivo = self.lista_archivos_widget.get(seleccion[0])
                self.archivo_seleccionado = os.path.join(self.carpeta_certificados, archivo)
                self.archivo_label.config(text=f"✅ SELECCIONADO: {archivo}", fg='#27ae60')
                self.estado_label.config(text=f"📄 ARCHIVO SELECCIONADO: {archivo}", fg='#3498db')
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo seleccionar el archivo: {str(e)}")
    
    def abrir_carpeta_certificados(self):
        """Abrir carpeta de certificados"""
        try:
            if os.path.exists(self.carpeta_certificados):
                os.startfile(self.carpeta_certificados)
                self.estado_label.config(text="📂 CARPETA ABIERTA", fg='#9b59b6')
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir la carpeta: {str(e)}")
    
    def limpiar_campos(self):
        """Limpiar todos los campos"""
        self.correo_entry.delete(0, tk.END)
        self.nombre_entry.delete(0, tk.END)
        self.archivo_label.config(text="📄 Ningún archivo seleccionado", fg='#f39c12')
        self.archivo_seleccionado = None
        self.lista_archivos_widget.selection_clear(0, tk.END)
        self.progress['value'] = 0
        self.estado_label.config(text="✅ CAMPOS LIMPIOS - LISTO PARA NUEVO ENVÍO", fg='#27ae60')
    
    def preparar_envio_masivo(self):
        """Preparar envío múltiple"""
        if not self.archivo_seleccionado:
            messagebox.showerror("Error", "❌ POR FAVOR SELECCIONA UN ARCHIVO PRIMERO")
            return
        
        correo = self.correo_entry.get().strip()
        nombre = self.nombre_entry.get().strip()
        
        if not correo or not nombre:
            messagebox.showerror("Error", "❌ POR FAVOR COMPLETA TODOS LOS CAMPOS")
            return
        
        try:
            cantidad = simpledialog.askinteger(
                "ENVÍO MÚLTIPLE RÁPIDO",
                "¿CUÁNTOS ENVÍOS IDÉNTICOS QUIERES HACER?",
                initialvalue=5,
                minvalue=1,
                maxvalue=50
            )
            
            if cantidad:
                self.realizar_envios_masivos(correo, nombre, cantidad)
        except:
            pass
    
    def realizar_envios_masivos(self, correo, nombre, cantidad):
        """Realizar envíos múltiples"""
        self.btn_enviar.config(state='disabled')
        self.btn_envio_masivo.config(state='disabled')
        self.progress['value'] = 0
        self.progress['maximum'] = cantidad
        
        def envios_masivos():
            exitosos = 0
            for i in range(cantidad):
                try:
                    self._enviar_correo_rapido(correo, nombre)
                    exitosos += 1
                except Exception as e:
                    print(f"Error en envío {i+1}: {e}")
                
                self.root.after(0, lambda: self.progress.config(value=i+1))
                self.root.after(0, lambda: self.estado_label.config(
                    text=f"🚀 ENVIANDO: {i+1}/{cantidad} - EXITOSOS: {exitosos}"
                ))
            
            self.root.after(0, self._finalizar_envios_masivos, exitosos, cantidad)
        
        thread = threading.Thread(target=envios_masivos)
        thread.daemon = True
        thread.start()
    
    def _enviar_correo_rapido(self, correo_destino, nombre):
        """Envío individual rápido"""
        mensaje = MIMEMultipart()
        mensaje['From'] = GMAIL_USER
        mensaje['To'] = correo_destino
        mensaje['Subject'] = "📋 Certificado Happy-KQ - Información Importante"
        
        html = f"""
        <html>
        <body style="font-family: Arial, sans-serif; margin: 0; padding: 20px; background: #f4f4f4;">
            <div style="max-width: 600px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1);">
                <div style="text-align: center; background: #2c3e50; color: white; padding: 20px; border-radius: 8px; margin-bottom: 20px;">
                    <h1 style="margin:0; font-size: 22px;">🚚 HAPPY-KQ LOGISTICS</h1>
                    <p style="margin:10px 0 0 0; opacity: 0.9;">Coordinación y Certificación</p>
                </div>
                
                <div style="background: #ecf0f1; padding: 15px; border-radius: 8px; margin: 15px 0;">
                    <h3 style="color: #2c3e50; margin: 0 0 10px 0;">👤 INFORMACIÓN DEL DESTINATARIO</h3>
                    <p style="color: #e74c3c; font-size: 16px; font-weight: bold; margin: 0;">{nombre}</p>
                </div>
                
                <div style="background: #d5edda; padding: 15px; border-radius: 8px; margin: 15px 0;">
                    <p style="color: #155724; margin: 0; font-size: 14px;">
                        <strong>✅ Documento adjunto:</strong> Encuentra toda la información necesaria en el archivo adjunto.
                    </p>
                </div>
                
                <div style="text-align: center; margin: 20px 0;">
                    <div style="background: #27ae60; color: white; padding: 12px; border-radius: 6px; display: inline-block;">
                        <strong>📦 INFORMACIÓN ENTREGADA EXITOSAMENTE</strong>
                    </div>
                </div>
                
                <div style="border-top: 1px solid #bdc3c7; padding-top: 15px; text-align: center;">
                    <p style="color: #7f8c8d; font-size: 11px; margin: 0;">
                        Happy-KQ Logistics • Sistema Automatizado • {datetime.now().strftime('%d/%m/%Y %H:%M')}
                    </p>
                </div>
            </div>
        </body>
        </html>
        """
        
        mensaje.attach(MIMEText(html, 'html'))
        
        # Adjuntar archivo
        with open(self.archivo_seleccionado, "rb") as attachment:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(attachment.read())
        
        encoders.encode_base64(part)
        nombre_archivo = os.path.basename(self.archivo_seleccionado)
        part.add_header('Content-Disposition', f"attachment; filename={nombre_archivo}")
        mensaje.attach(part)
        
        # Enviar correo
        server = smtplib.SMTP(GMAIL_SMTP, GMAIL_PORT)
        server.starttls()
        server.login(GMAIL_USER, GMAIL_PASSWORD)
        server.send_message(mensaje)
        server.quit()
    
    def _finalizar_envios_masivos(self, exitosos, total):
        """Finalizar envíos masivos"""
        self.btn_enviar.config(state='normal')
        self.btn_envio_masivo.config(state='normal')
        self.limpiar_campos()
        
        messagebox.showinfo(
            "✅ ENVÍOS COMPLETADOS", 
            f"🚀 PROCESO TERMINADO\n\n"
            f"Total: {total} envíos\n"
            f"Exitosos: {exitosos}\n"
            f"Fallidos: {total - exitosos}"
        )
        
        self.estado_label.config(text="✅ ENVÍOS MASIVOS COMPLETADOS", fg='#27ae60')
    
    def enviar_correo(self):
        """Envío individual"""
        if not self.archivo_seleccionado:
            messagebox.showerror("Error", "❌ POR FAVOR SELECCIONA UN ARCHIVO")
            return
        
        correo_destino = self.correo_entry.get().strip()
        nombre = self.nombre_entry.get().strip()
        
        if not correo_destino or not nombre:
            messagebox.showerror("Error", "❌ POR FAVOR COMPLETA TODOS LOS CAMPOS")
            return
        
        # Confirmación rápida
        confirmar = messagebox.askyesno(
            "CONFIRMAR ENVÍO",
            f"¿Enviar información a:\n\n"
            f"📧 {correo_destino}\n"
            f"👤 {nombre}\n"
            f"📄 {os.path.basename(self.archivo_seleccionado)}"
        )
        
        if not confirmar:
            return
        
        self.btn_enviar.config(state='disabled', text="⏳ ENVIANDO...")
        self.estado_label.config(text="🚀 ENVIANDO INFORMACIÓN...", fg='#f39c12')
        self.progress.start()
        
        thread = threading.Thread(target=self._procesar_envio_rapido, 
                                 args=(correo_destino, nombre))
        thread.daemon = True
        thread.start()
    
    def _procesar_envio_rapido(self, correo_destino, nombre):
        """Procesar envío individual"""
        try:
            self._enviar_correo_rapido(correo_destino, nombre)
            self.root.after(0, self._envio_exitoso)
        except Exception as e:
            self.root.after(0, lambda: self._envio_fallado(str(e)))
    
    def _envio_exitoso(self):
        """Éxito en envío individual"""
        self.progress.stop()
        self.btn_enviar.config(state='normal', text="🚀 ENVIAR RÁPIDO")
        self.estado_label.config(text="✅ ¡INFORMACIÓN ENVIADA EXITOSAMENTE!", fg='#27ae60')
        self.limpiar_campos()
        messagebox.showinfo("✅ ÉXITO", "¡Información enviada correctamente!")
    
    def _envio_fallado(self, error):
        """Error en envío individual"""
        self.progress.stop()
        self.btn_enviar.config(state='normal', text="🚀 ENVIAR RÁPIDO")
        self.estado_label.config(text="❌ ERROR EN EL ENVÍO", fg='#e74c3c')
        messagebox.showerror("❌ ERROR", f"No se pudo enviar la información:\n\n{error}")

# EJECUCIÓN PRINCIPAL
if __name__ == "__main__":
    try:
        root = tk.Tk()
        app = EnvioCertificados(root)
        root.mainloop()
    except Exception as e:
        print("Error:", e)
        input("Presiona Enter para salir...")