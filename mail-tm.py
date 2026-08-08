import requests, json, os
url = "https://api.mail.tm"
print("Enter your mail.tm account data.")
mail = input("Mail: ")
passwd = input("Password: ")
h1 = {"Content-Type": "application/json"}
r1 = requests.post(url + "/token", headers=h1, json={"address": mail, "password": passwd})

if os.name == "nt":
    os.system("cls")
else:
    os.system("clear")

if r1.status_code != 200:
    print("Wrong password or servers are having problems.")
    input()
    exit(1)

token = json.loads(r1.text)["token"]

h2 = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {token}"
}

r2 = requests.get(url + "/messages", headers=h2)

for tmp in json.loads(r2.text)["hydra:member"]:
    print("From: " + tmp["from"]["address"])
    print("Subject: " + tmp["subject"])
    r3 = requests.get(url + f"/messages/{tmp["id"]}", headers=h2)
    print("="*20)
    print(json.loads(r3.text)["text"])
    print("="*20)
    print("")
input()
