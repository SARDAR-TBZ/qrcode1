import qrcode

url = input("enter the URL: ").strip()
file_path = "location for save qrddode.png"

if url:
    qr = qrcode.QRCode()
    qr.add_data(url)

    img = qr.make_image()
    img.save(file_path)
    print(f"QR code saved to {file_path}")
else:
    print("Invalid URL. Please enter a valid URL.")
