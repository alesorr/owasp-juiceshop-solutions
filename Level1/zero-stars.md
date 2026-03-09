## Zero Stars
### Challange: Give a devastating zero-star feedback to the store.

First thing to do is open the browser and connect Proxy to Burp Suite. Then
1. Intercept the POST request (POST /api/Feedbacks/)
2. Send it to the Repeater
3. Modify the RATING value into the form ("rating":0)
4. Send it to the backend
5. Successfully solved the challange