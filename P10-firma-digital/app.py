from flask import Flask, render_template, request
import rsa
import os

app = Flask(__name__)

def llave_publica():
    with open("public_key1.pem", "rb") as file:
        return rsa.PublicKey.load_pkcs1(file.read())

def llave_privada():
    with open("private_key1.pem", "rb") as file:
        return rsa.PrivateKey.load_pkcs1(file.read())

@app.route('/', methods=['GET', 'POST'])
def index():
    mensaje = ""
    if request.method == 'POST':
        # Recibir el archivo subido desde el formulario
        archivo = request.files.get('archivo')
        accion = request.form.get('accion')

        if not archivo or archivo.filename == '':
            mensaje = "Por favor selecciona un archivo."
        else:
            try:
                pub_key = llave_publica()
                priv_key = llave_privada()
                contenido = archivo.read()

                if accion == 'firmar':
                    # Generar firma con SHA-256
                    firma = rsa.sign(contenido, priv_key, 'SHA-256')
                    with open("firma_documento.bin", "wb") as f:
                        f.write(firma)
                    mensaje = f"Documento '{archivo.filename}' firmado exitosamente."

                elif accion == 'verificar':
                    if not os.path.exists("firma_documento.bin"):
                        mensaje = "No existe 'firma_documento.bin'. Debe firmar un archivo primero."
                    else:
                        with open("firma_documento.bin", "rb") as file_firma:
                            firma = file_firma.read()

                        try:
                            rsa.verify(contenido, firma, pub_key)
                            mensaje = "Documento validado: La firma es correcta."
                        except rsa.VerificationError:
                            mensaje = "Documento alterado: La firma no coincide."

            except FileNotFoundError:
                mensaje = "Error: No se encontraron las llaves (.pem)."
            except Exception as e:
                mensaje = f"Error al procesar: {e}"

    return render_template('index.html', mensaje=mensaje)

if __name__ == '__main__':
    app.run(debug=True)