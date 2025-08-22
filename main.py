import qrcode as qr

# Create a QR code with a specific URL
img = qr.make("https://www.youtube.com/watch?v=VbDx4-8VEgs")
# Save the QR code image to a file
img.save("qrcode.png")