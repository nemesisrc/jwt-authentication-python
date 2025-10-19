#pip install pyjwt(not case-sensitive)
#import commmands are case-sensitive("import JWT" is wrong due to case-sensitivity)
import jwt

#secret signing key
signing_key = "nemesis123"

#actual data to encode
payload = {
    "user_id": 42,
    "username": "john_doe",
    "age": 30
}

#headers (optional)
headers = {
    "alg": "HS256",
    "typ": "JWT"
}

#creating the JWT(encoding)
token = jwt.encode(payload, signing_key, algorithm="HS256", headers=headers)
print("Generated JWT:", token)

#decoding the JWT
decoded_payload = jwt.decode(token, signing_key, algorithms=["HS256"])
print("Decoded Payload:", decoded_payload)