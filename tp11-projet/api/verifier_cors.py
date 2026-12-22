import requests

url = "http://127.0.0.1:8000/v1/predict"

for origine in [
    "http://localhost:8081",
    "http://localhost:8082",
    "http://localhost:9999"
]:
    r = requests.options(
        url,
        headers={
            "Origin": origine,
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "content-type,x-api-key"
        },
        timeout=10
    )
    autorisee = r.headers.get("access-control-allow-origin") == origine
    print(origine, "->", r.status_code, "autorisee" if autorisee else "REFUSEE")
