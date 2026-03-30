import requests
import urllib
import urllib.request

url = 'https://pudim.com.br'
try:
    requests.get(url)
except:
    print('\033[0;31mO site está indisponível\033[m ')
else:
    print('\033[0;34mO site está disponível\033[m')

#segundo jeito
try:
    site = urllib.request.urlopen('https://pudim.com.br')
except urllib.error.URLError:
    print('Deu erro')
else:
    print('Tudo OK')
    print(site.read())