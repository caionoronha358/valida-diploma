import qrcode

# Link do site (você vai trocar depois pelo link real do Render)
# Por enquanto, é um link de exemplo
LINK_VALIDACAO = "https://valida-diploma.onrender.com/verificar?protocolo=PTRC7887149663128MEC"

# Gera o QR Code
qr = qrcode.QRCode(version=1, box_size=10, border=4)
qr.add_data(LINK_VALIDACAO)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save("qrcode_jeferson.png")

print("✅ QR Code gerado com sucesso!")
print(f"📄 Arquivo salvo como: qrcode_jeferson.png")
print(f"🔗 Link embutido: {LINK_VALIDACAO}")