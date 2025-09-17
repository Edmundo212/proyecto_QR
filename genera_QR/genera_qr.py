import qrcode
from PIL import Image
import os

output_dir = "QR_personalizado"
os.makedirs(output_dir, exist_ok=True)

logo_path = "logo/logo.jpeg"
qr_size = 500

nombre = input("Ingrese su nombre: ")
dni = input("Ingrese su DNI: ")
email = input("Ingrese su email: ")

data = f"Nombre: {nombre}, DNI: {dni}, Email: {email}"

qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)
qr.add_data(data)
qr.make(fit=True)

img_qr = qr.make_image(fill_color="black", back_color="white").convert('RGB')

try:
    logo = Image.open(logo_path)
    logo_size_ratio = 0.25
    logo_w = int(img_qr.size[0] * logo_size_ratio)
    logo_h = int(img_qr.size[1] * logo_size_ratio)
    logo = logo.resize((logo_w, logo_h))

    pos_w = (img_qr.size[0] - logo.size[0]) // 2
    pos_h = (img_qr.size[1] - logo.size[1]) // 2

    img_qr.paste(logo, (pos_w, pos_h))
except FileNotFoundError:
    print(f"⚠️ No se encontró el logo en '{logo_path}', se generará sin logo.")
except Exception as e:
    print(f"❌ Error al procesar el logo: {e}")

img_qr = img_qr.resize((qr_size, qr_size))

output_path = os.path.join(output_dir, f"qr_{dni}.png")
img_qr.save(output_path)

print(f"✅ ¡QR generado exitosamente en: {output_path}!")