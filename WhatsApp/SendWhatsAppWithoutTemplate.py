import requests
import json

url = "https://www.onurix.com/api/v1/whatsapp/send/no-template?key=AQUI_SU_KEY&client=AQUI_SU_CLIENT_ID&phone-sender-id=AQUI_EL_ID_DEL_NUMERO_DE_TELEFONO_REMITENTE"

payload = {
    "from_phone_meta_id": "AQUI_ID_META_PHONE",
    "phone": "AQUI_EL_NUMERO_DE_CELULAR",
    "message": {
        "type" : "text",
        "value": "AQUI_EL_MENSAJE"
    }
}

# Para enviar un archivo, quite los comentarios de este bloque. Tipos: "image", "document", "video" o "audio".
# payload["message"] = {
#     "type": "document",
#     "value": {
#         "link": "AQUI_URL_HTTPS_PUBLICA_DEL_ARCHIVO", # O "meta_media_id" con el ID de un archivo ya subido a Meta, nunca ambos
#         "filename": "AQUI_NOMBRE_DEL_ARCHIVO.pdf", # Solo para "document", donde es obligatorio
#         "caption": "AQUI_TEXTO_QUE_ACOMPANA_AL_ARCHIVO" # Opcional, hasta 1024 caracteres. No aplica a "audio"
#     }
# }
headers = {
  'Content-Type': 'application/json'
}

response = requests.post(url, headers=headers, data=json.dumps(payload))

print(response.json())
