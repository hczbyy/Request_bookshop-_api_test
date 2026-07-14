from fastapi import FastAPI, Depends, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from datetime import datetime, timedelta
import sqlite3
import os

app = FastAPI(title="书店管理员后台Mock接口")

# 跨域放行
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "msg": "书店管理员Mock服务运行正常",
        "document_url": "http://127.0.0.1:8000/docs",
        "login_api": "POST /api/admin/login",
        "token_expire": "10分钟"
    }


# sqlite数据库
engine = create_engine("sqlite:///book.db", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


# 数据表：管理员、图书
class Admin(Base):
    __tablename__ = "admin"
    id = Column(Integer, primary_key=True)
    account = Column(String)
    password = Column(String)


class Book(Base):
    __tablename__ = "book"
    id = Column(Integer, primary_key=True)
    book_name = Column(String)
    author = Column(String)
    price = Column(Float)


# 创建表
Base.metadata.create_all(bind=engine)


# ============ 自动修复表结构（确保book表有stock列）============
def ensure_table_columns():
    """确保数据库表包含所有必需的列"""
    try:
        conn = sqlite3.connect("book.db")
        cursor = conn.cursor()

        cursor.execute("PRAGMA table_info(book)")
        columns = [col[1] for col in cursor.fetchall()]

        if "stock" not in columns:
            print("检测到book表缺少stock列，正在添加...")
            try:
                cursor.execute("ALTER TABLE book ADD COLUMN stock INTEGER DEFAULT 0")
                conn.commit()
                print("✅ stock列添加成功")
            except sqlite3.OperationalError as e:
                print(f"添加列失败: {e}")
        else:
            print("✅ book表结构完整")

        conn.close()
    except Exception as e:
        print(f"⚠️ 表结构检查失败: {e}")


ensure_table_columns()


# ======================================

# 初始化管理员账号 + 测试图书
def init_data():
    db = SessionLocal()
    try:
        if not db.query(Admin).count():
            db.add(Admin(account="admin", password="123456"))
            print("✅ 初始化管理员账号")

        if not db.query(Book).count():
            db.add_all([
                Book(book_name="Python接口自动化", author="测试大佬", price=49.9),
                Book(book_name="红楼梦", author="曹雪芹", price=36.5),
                Book(book_name="三体", author="刘慈欣", price=68.0)
            ])
            print("✅ 初始化测试图书")

        db.commit()
        print("✅ 所有初始化数据完成")
    except Exception as e:
        print(f"❌ 初始化数据失败: {e}")
        db.rollback()
    finally:
        db.close()


init_data()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Token存储
token_store = {}
TOKEN_EXPIRE = timedelta(minutes=10)  # 🔑 Token 10分钟过期


def resp(code=0, msg="操作成功", data=None):
    return {"code": code, "msg": msg, "data": data}


class LoginReq(BaseModel):
    account: str
    password: str


class BookReq(BaseModel):
    book_name: str
    author: str
    price: float


# ==================== Token鉴权 ====================
def check_token(Authorization: str = Header(...)):
    """
    Token鉴权函数 - 从请求头 Authorization 获取 Token
    验证Token是否存在、是否有效、是否过期（10分钟）
    """
    if not Authorization:
        raise HTTPException(status_code=200, detail=resp(1001, "未登录，缺少Token"))

    # 处理 Bearer 前缀
    if Authorization.startswith("Bearer "):
        token = Authorization.replace("Bearer ", "")
    else:
        token = Authorization

    # 验证 Token 是否存在
    if token not in token_store:
        raise HTTPException(status_code=200, detail=resp(1002, "Token无效，请重新登录管理员账号"))

    # 验证 Token 是否过期（10分钟）
    if datetime.now() > token_store[token]:
        del token_store[token]
        raise HTTPException(status_code=200, detail=resp(1003, "Token已过期（10分钟），请重新登录"))

    return True


# ==================== 管理员登录接口 ====================
@app.post("/api/admin/login")
def admin_login(req: LoginReq, db: Session = Depends(get_db)):
    admin = db.query(Admin).filter(Admin.account == req.account, Admin.password == req.password).first()
    if not admin:
        return resp(2001, "管理员账号或密码错误")

    # 生成新Token，设置10分钟过期
    new_token = f"admin_token_{int(datetime.now().timestamp())}"
    token_store[new_token] = datetime.now() + TOKEN_EXPIRE  # 10分钟后过期

    print(f"🔑 生成 Token: {new_token}，有效期至: {token_store[new_token].strftime('%Y-%m-%d %H:%M:%S')}")

    return resp(data={
        "token": new_token,
        "admin_account": admin.account,
        "expire_time": (datetime.now() + TOKEN_EXPIRE).strftime("%Y-%m-%d %H:%M:%S"),
        "expire_minutes": 10
    })


# ==================== 刷新Token接口 ====================
@app.get("/api/admin/refresh", dependencies=[Depends(check_token)])
def refresh_admin_token(Authorization: str = Header(...)):
    """
    刷新Token，重置10分钟有效期
    需要传入当前有效的Token
    """
    # 获取当前Token
    if Authorization.startswith("Bearer "):
        old_token = Authorization.replace("Bearer ", "")
    else:
        old_token = Authorization

    # 删除旧Token
    if old_token in token_store:
        del token_store[old_token]

    # 生成新Token
    new_token = f"admin_token_{int(datetime.now().timestamp())}"
    token_store[new_token] = datetime.now() + TOKEN_EXPIRE

    print(f"🔄 刷新 Token: {new_token}，有效期至: {token_store[new_token].strftime('%Y-%m-%d %H:%M:%S')}")

    return resp(data={
        "new_token": new_token,
        "expire_time": (datetime.now() + TOKEN_EXPIRE).strftime("%Y-%m-%d %H:%M:%S"),
        "expire_minutes": 10
    })


# ==================== 图书接口（全部需要 token）====================
@app.get("/api/book/list", dependencies=[Depends(check_token)])
def get_book_list(page: int = 1, size: int = 10, keyword: str = "", db: Session = Depends(get_db)):
    query = db.query(Book)
    if keyword:
        query = query.filter(Book.book_name.like(f"%{keyword}%"))
    book_list = query.offset((page - 1) * size).limit(size).all()
    res = [{"id": b.id, "book_name": b.book_name, "author": b.author, "price": b.price} for b in book_list]
    return resp(data=res)


@app.post("/api/book/add", dependencies=[Depends(check_token)])
def add_book(info: BookReq, db: Session = Depends(get_db)):
    new_book = Book(book_name=info.book_name, author=info.author, price=info.price)
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return resp(msg="新增图书成功", data={"book_id": new_book.id})


@app.put("/api/book/update/{book_id}", dependencies=[Depends(check_token)])
def update_book(book_id: int, info: BookReq, db: Session = Depends(get_db)):
    book = db.query(Book).get(book_id)
    if not book:
        return resp(4001, "图书不存在")
    book.book_name = info.book_name
    book.author = info.author
    book.price = info.price
    db.commit()
    return resp(msg="修改图书成功")


@app.delete("/api/book/del/{book_id}", dependencies=[Depends(check_token)])
def del_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).get(book_id)
    if not book:
        return resp(4001, "图书不存在")
    db.delete(book)
    db.commit()
    return resp(msg="删除图书成功")


@app.get("/api/book/{book_id}", dependencies=[Depends(check_token)])
def book_detail(book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).get(book_id)
    if not book:
        return resp(4001, "图书不存在")
    return resp(data={"id": book.id, "book_name": book.book_name, "author": book.author, "price": book.price})


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)