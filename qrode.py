import qrcode

url = input("enter the URL: ").strip()
file_path = "location for save qrddode.png"

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()
img.save(file_path)
