import requests
base_url = "http://127.0.0.1:8000/api"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0",
    "Referer": "http://127.0.0.1:8000/api",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Accept": "application/json, text/plain, */*"
}
class base_api:
    def __init__(self):
        self.base_url = base_url
        self.headers = HEADERS
        self.token = ""
        self.session = requests.Session()
        self.session.headers.update(self.headers)

    def get_token(self):
        url = "http://127.0.0.1:8000/api/admin/login"
        payload = {"account": "admin", "password": "123456"}
        res = self.session.post(url=url,json=payload,timeout=10)
        json_data = res.json()
        if json_data["code"]==0:
            self.token = json_data["data"]["token"]
            self.session.headers["Authorization"] = f"Bearer {self.token}"
            print("token已加载")
        else:
            print("token加载失败")
        return self.token

    def get(self,path,params=None,headers=None):
        url = self.base_url + path
        res = self.session.get(url,params=params,headers=headers)
        data = res.json()
        return data

    def post(self, path, json=None,headers=None):
        url = self.base_url + path
        res = self.session.post(url, json=json,headers=headers)
        data =res.json()
        return data

    def put(self, path, json=None,headers=None):
        url = self.base_url + path
        res = self.session.put(url, json=json,headers=headers)
        data =res.json()
        return data

    def delete(self, path, id,headers=None):
        url = self.base_url + path +f"/{id}"
        res = self.session.delete(url,headers=headers)
        data =res.json()
        return data




