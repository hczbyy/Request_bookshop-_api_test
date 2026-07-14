import allure
import yaml
import pytest
from book_op import login_web
def get_abnormal_users():
    with open("E:\练习三\confirm\id_pwd.yaml", "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    groups = data["abnormal_accounts"].values()
    return [{"account":g["username"], "password":g["password"]} for g in groups]


pwd_list = get_abnormal_users()



@allure.title("登录接口测试")
@pytest.fixture()
def session():
    ap=login_web()
    yield ap

@allure.feature("异常账号登录测试")
@pytest.mark.parametrize("id_pwd",pwd_list)
def test_ill_login(session,id_pwd):
    resp=session.book_login(user_pwrod=id_pwd)
    print(resp["msg"])
    assert resp["code"]==2001,"异常账号登录成功"


@allure.story("正常账号密码登录")
def test_normal_login(session):
    pwd = {"account": "admin", "password": "123456"}
    resp = session.book_login(user_pwrod=pwd)
    print(resp["msg"])
    assert resp["code"]==0,"正确账号密码登录异常"