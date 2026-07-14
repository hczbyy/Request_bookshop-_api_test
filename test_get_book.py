from book_op import login_web
import allure
import pytest
invalid_token = "admin_token_17839776608"
@allure.title("测试图书查询接口")
@pytest.fixture()
def session():
    ap = login_web()
    ap.get_token()
    yield ap

@allure.feature("无效token访问get")
def test_invalid_token(session):
    session.headers.pop("Authorization", None)
    session.headers["Authorization"] = f"Bearer {invalid_token}"
    resp = session.search_books(headers=session.headers)
    assert resp["detail"]["code"] == 1002
    assert resp["detail"]["msg"] =="Token无效，请重新登录管理员账号"


@allure.feature("正常携带token访问书库列表")
def test_get_list(session):
    desp = session.search_books()
    assert desp["code"] == 0,"访问异常"
    print(f"共有{len(desp['data'])}本小说")
    for item in desp["data"] :
        print(f"编号{item['id']},书名{item['book_name']}")


@allure.feature("访问不存在的书")
def test_no_book_by_keyword(session,book_name="Pydathon"):
    params = {"keyword": f"{book_name}"}
    desp = session.search_book(params=params)
    assert desp["data"] == [],'keyword查找异常'

@allure.feature("访问不存在的书")
def test_no_book_by_id(session,id=2):
    params = {"id": f"{id}"}
    desp = session.search_book(params=params)
    assert desp["data"] == [],"id查找异常"