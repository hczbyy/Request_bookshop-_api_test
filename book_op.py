from public_session import base_api

class login_web(base_api):
    def book_login(self,path='/admin/login',user_pwrod=None, headers=None):
        res = self.post(path=path,json=user_pwrod, headers=headers)
        return res

    #刷新token
    def refresh_token(self):
        self.get_token()

    # 新增headers入参
    def search_books(self,path="/book/list",params=None, headers=None):
        res = self.get(path=path,params=params, headers=headers)
        return res

    def search_book(self,path="/book/list",params=None, headers=None):
        res = self.get(path=path,params=params, headers=headers)
        return res


    def add_new_book(self,path="/book/add",book_inf=None, headers=None):
        res = self.post(path=path,json=book_inf, headers=headers)
        return res

    def update_book_inf(self, update_inf=None, headers=None):
        # 从传参里拿到要修改的图书id
        book_id = update_inf["id"]
        # 动态拼接路径，统一加开头斜杠
        path = f"/book/update/{book_id}"
        res = self.put(path, json=update_inf, headers=headers)
        return res

    def delete_book(self,path='/book/del',id=None, headers=None):
        res = self.delete(path=path,id=id, headers=headers)
        return res
