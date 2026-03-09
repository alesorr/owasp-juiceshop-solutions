import requests

base = "http://10.6.6.12:3000"

s = requests.Session()

# 1. ottieni captcha
captcha_req = s.get(base + "/api/Captcha")
captcha_data = captcha_req.json()

captcha_id = captcha_data["captchaId"]
captcha_answer = captcha_data["answer"]

print("Captcha:", captcha_data["captcha"])
print("Answer:", captcha_answer)

# 2. invia feedback con rating 0
payload = {
    "comment": "automation zero stars",
    "rating": 0,
    "captchaId": captcha_id,
    "captcha": captcha_answer
}

r = s.post(base + "/api/Feedbacks", json=payload)

print("Status:", r.status_code)
print(r.text)