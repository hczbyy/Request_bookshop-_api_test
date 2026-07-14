import allure
import pytest
from book_op import login_web

def search_all_book(session):
    resp = session.search_book()
    print(f"共有{len(resp['data'])}本小说")
    for item in resp["data"]:
        print(f"原编号{item['id']},书名{item['book_name']},作者{item['author']},价格{item['price']}")



@allure.title("修改删除功能测试")
@pytest.fixture()
def session():
    ap=login_web()
    ap.get_token() # 先获取权限
    yield ap



@allure.feature("修改测试测试")
def test_udate(session):
    search_all_book(session)
    update_inf = {"id":1,"book_name": "接口功能测试", "author": "1", "price": 100}
    res = session.update_book_inf(update_inf=update_inf)
    print(res)
    assert res["code"] == 0
    search_all_book(session)

@allure.feature("删除接口测试")
#删除不纯在的书
def test_delete1(session):
    search_all_book(session)
    resp = session.delete_book(id=9)
    assert resp["code"] == 4001
    search_all_book(session)


def test_delete2(session):
    search_all_book(session)
    resp = session.delete_book(id=1)
    assert resp["code"] == 0
    search_all_book(session)