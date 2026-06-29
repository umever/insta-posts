import requests
import base64
import json

paytmParams = dict()

paytmParams["phone"] = "7777777777";
scopes = ['paytm'];
paytmParams["scopes"] = scopes;

post_data = json.dumps(paytmParams)

auth = "Basic " + base64.b64encode("CLIENT_ID" + ":" + "CLIENT_SECRET")

# for Staging
url = "https://accounts-uat.paytm.com/v4/signin/otp/sv1/?locale=en-IN"

# for Production
# url = "https://accounts.paytm.com/v4/signin/otp/sv1/?locale=en-IN"
response = requests.post(url, data = post_data, headers = {"Authorization": auth,"x-device-identifier": "Device123","Content-type": "application/json"}).json()
print(response)
