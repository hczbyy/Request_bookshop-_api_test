# Request_bookshop-_api_test
对bookshop的一些接口进行测试，主要测试登录、提交、修改、查找、删除接口，包含Post、Get、Put、delete等方法的练习

## 仓库结构

```text
Request_bookshop-_api_test/
├── 书店系统搭建/          # 被测书店系统（FastAPI Mock 服务 + 简易前端）
│   ├── main.py            # 后端：管理员登录、图书增删改查接口（SQLite）
│   └── index.html         # 简易前端，方便抓包理解
├── book_op.py             # 接口操作封装（登录、图书操作）
├── public_session.py      # 公共请求封装（base_api）
├── book.yaml              # 存放要加入书籍的信息（测试数据）
├── id_pwd.yaml            # 存放不同的账号密码（登录接口异常用例）
├── test_add_book.py       # 新增图书接口测试（POST）
├── test_get_book.py       # 查询图书接口测试（GET）
├── test_login.py          # 登录接口测试
├── test_update_delete.py  # 修改/删除接口测试（PUT/DELETE）
└── README.md
```

## 书店系统搭建

被测系统为一个基于 FastAPI + SQLite 的"书店管理员后台 Mock 接口"服务，提供管理员登录（Token 10 分钟过期）和图书的查询、新增、修改、删除接口。

### 启动方式

```bash
cd 书店系统搭建
pip install fastapi uvicorn sqlalchemy
python main.py
```

启动后访问：

- 服务首页：<http://127.0.0.1:8000>
- 在线接口文档：<http://127.0.0.1:8000/docs>

默认管理员账号：`admin` / `123456`。数据库文件 `book.db` 会在首次启动时自动创建。

## 测试说明

测试脚本位于仓库根目录，通过 `book_op.py` 和 `public_session.py` 封装接口请求，覆盖登录、新增、查询、修改、删除接口，包含 Post、Get、Put、Delete 方法的练习。
