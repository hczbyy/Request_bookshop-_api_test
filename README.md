# Request_bookshop-_api_test
对bookshop的一些接口进行测试，主要测试登录、提交、修改、查找、删除接口，包含Post、Get、Put、delete等方法的练习
结构图大致为
├── confirm/
│   ├─ book.yaml #存放一些要加入书籍的信息
│   └─ id\_pwd.yaml  #存放不同的账号密码主要为异常，测试登录接口
├── report
├── server/
│   ├── .pytest\_cache
│   ├── web/
│   │   └─ index.html  #简易前端方便抓包理解
│   ├── book.db
│   ├── main.py  #测试后端代码
│   ├── book\_op.py        #操作书籍方法
│   ├── public\_session.py   #公用post等
│   ├── test\_add\_book.py    #功能接口测试测post方法添加书籍信息，和特殊测试样例
│   ├── test\_get\_book.py
│   ├── test\_login.py
│   └── test\_update\_delete.py
