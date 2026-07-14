from book_op import login_web
import allure
import pytest
import yaml
def get_book_yaml():
    with open(r"E:\练习三\confirm\book.yaml","r",encoding="utf-8") as f:
         return  yaml.safe_load(f)

invalid_token = "admin_token_17839776608"
@allure.title("添加小说接口测试post")
@pytest.fixture(scope="module")
def session():
    ap = login_web()
    ap.get_token()
    yield ap


# """" 批量加入五本小说   """
@pytest.mark.parametrize("book_data",get_book_yaml())
def  test_add_novel(session,book_data):
    resp = session.add_new_book(book_inf=book_data)
    assert resp["code"] == 0
    assert resp["msg"] =="新增图书成功"



#def test_in_token_add(session):
#    book_data = {"book_name": "凡人修仙传", "author": "张玄", "price": "29.9"}
#    session.headers.pop("Authorization", None)
#    session.headers["Authorization"] = f"Bearer {invalid_token}"
#    resp = session.add_new_book(book_inf=book_data,headers=session.headers)
#    session.refresh_token()
#    assert resp["detail"]["code"] == 1002
#    assert resp["detail"]["msg"] == "Token无效，请重新登录管理员账号","token异常也可以添加"

  #测试非法输入s
#book1 = {"book_name": "", "author": "张玄","price": "29.9"}
#book2 = {"book_name": "都市医圣", "author": "","price": "29.9"}
#book3 = {"book_name": "都市医圣", "author": "张玄","price": ""}
#book_list = [book1,book2,book3]
#@pytest.mark.parametrize("book_data1",book_list)
#def test_ill_add(session,book_data1):
#    resp = session.add_new_book(book_inf=book_data1)
#    print(resp)
#   assert resp["code"] != 0,"非法数据插入成功"
