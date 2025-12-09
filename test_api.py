import requests
headers = {
'Authorization': 'Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0cmFuc2FjdGlvbl9pZCI6IjE4NWY0YTVjLWYxMmItNDc5ZS05NTJiLWMxMjk0ZjEzZjE5ZiIsInN1YiI6ImZkZjNjMWQzLWQxMjktMTFmMC1hMDI3LWQ3NjJmMDVjNzRjOCIsImF1ZCI6WyJyZXN0c2VydmljZSJdLCJ1c2VyX25hbWUiOiJxdXllbm5ndXllbjA4MzAwNEBnbWFpbC5jb20iLCJzY29wZSI6WyJyZWFkIl0sImlzcyI6Imh0dHBzOi8vbG9jYWxob3N0IiwibmFtZSI6InF1eWVubmd1eWVuMDgzMDA0QGdtYWlsLmNvbSIsInV1aWRfYWNjb3VudCI6ImZkZjNjMWQzLWQxMjktMTFmMC1hMDI3LWQ3NjJmMDVjNzRjOCIsImF1dGhvcml0aWVzIjpbIlVTRVIiLCJUUkFDS18yIl0sImp0aSI6ImEyODljNzg2LTYyYjUtNDNjYy05YmE2LTFiMjg4MmFhMmE0ZCIsImNsaWVudF9pZCI6ImFkbWluYXBwIn0.H7rDqzSFgnqs02Y9OKh_5KS9lcEgkngwoY0M1T2co4oMmRM1VCKhY9Ms_LmUlrhUy1Ky_RWQrmSfHNhtdyJeUUEz-OyZw__ESr7iZmzklQxK-8qCZRTNcjtANpq65kUPRFUzt10s42TlBJFwoEsggZDEGE9PPcm2kroCDZ_WdlcW_Z498vs8_-n9-nwAVG9YALzP4UMDY5i2JCrZhvZoLzj-6lkgotmT_kLrNmLXF-iJJJnfZ-xO7sGfLLv3Vq6H7YqH30OwkAfdPAZWa191H3vfu7Bex3UG7wh_6NVVr8E_S2gqyf1ji9gFivdy-cYuOV7KuJmlToGLhGFggKoO1g',
'Token-id': '4525a88b-e83a-4f0c-e063-62199f0a3a11',
'Token-key': 'MFwwDQYJKoZIhvcNAQEBBQADSwAwSAJBALxmn+cb8EF36AKiaVtVQNBnABm5PxL1gjwAb8FTEJC806mpx71sKqzdPIvmHRiKbXFD8z5LiLlvEENDd3rqwhECAwEAAQ==',
'Content-Type': 'application/json',
}
json_data = {
'model': 'vnptai_hackathon_large',
'messages': [
{
'role': 'user',
'content': 'Hi, VNPT AI.',
},
],
'temperature': 1.0,
'top_p': 1.0,
'top_k': 20,
'n': 1,
'max_completion_tokens': 10,
}
response =requests.post('https://api.idg.vnpt.vn/data-service/v1/chat/completions/vnptai-hackathon-large', headers=headers, json=json_data)
print(response.json())