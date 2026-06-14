#I am going to show a live example of the method 1

import requests
endpoints=[
'username',
'password']

base_url='https://jwt-authentication-bypass-via-flawed-signature-verification.portswigger.net'
r=requests.get(base_url)

print(r.ststus_code)

if response == 200:
   print('vulrability founded!!')
else:
   print('vulrability not found')

