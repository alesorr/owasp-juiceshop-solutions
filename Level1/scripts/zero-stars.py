import requests

url = "http://localhost:3000/api/Feedbacks"

for rating in [-1, 0, 6, 999]:
    payload = {
        "comment": f"rating test {rating}",
        "rating": rating
    }

    r = requests.post(url, json=payload)

    print(f"rating {rating} -> {r.status_code}")