import os
import pyaes

##abrir aquivo criptografado

file_name = 'teste.txt.ransomware'
file = open(file_name, 'rb')
file_data = file.read()
file.close()

##chave de descriptografia

key = b'testeransonwares'
aes = pyaes.AESModeOfOperationCTR(key)
decrypt)data = aes.decrypt(file_data)

###remover criptografia
os.remove(file_name)

###criar um noco arquivo descriptografado
new_file = 'teste.txt'
new_file = open(f'{new_file}', 'wb')
new_file.write(decrypt_data)
new_file.close()