import requests
headers ={
'Accept':'application/json'
}
params = {
     'client':'AQUI_SU_CLIENT',
     'key':'AQUI_SU_KEY',
     'id':'AQUI_ID_DEL_ENVIO',#EL PRIMER "id" DE LA RESPUESTA DEL ENVIO. NO ES EL "id" QUE ESTA DENTRO DE "data"
     'limit':50,#MENSAJES POR PAGINA, MAXIMO 100
}

while True:
    r = requests.get('https://www.onurix.com/api/v1/messages-state', headers = headers, params = params)
    result = r.json()

    if not r.ok:
        print(result)
        break

    for message in result['messages']:
        print(message)

    # Una pagina puede llegar vacia: solo next_page en None indica que no hay mas mensajes.
    if result['next_page'] is None:
        break
    params['page'] = result['next_page']
