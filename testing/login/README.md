# 登录功能测试文档

本目录包含了登录功能的完整测试套件，包括服务器端和客户端测试。

## 测试结构

```
testing/login/
├── test_server_login.py        # 服务器端登录API测试
├── test_client_login.test.tsx  # 客户端登录组件测试
├── jest.config.js             # Jest配置文件
├── setup.py                   # Python测试环境设置
└── README.md                  # 本文档
```

## 服务器端测试 (test_server_login.py)

### 测试覆盖范围

1. **成功登录场景**
   - 使用用户名登录
   - 使用手机号登录
   - 不同角色用户登录（记录员、管理员、医生）

2. **登录失败场景**
   - 用户名不存在
   - 密码错误
   - 用户被禁用
   - 缺少必填字段
   - 空凭据

3. **Token管理**
   - 刷新token成功
   - 无效token处理
   - 缺少token处理

4. **数据完整性**
   - 返回数据结构验证
   - 用户信息完整性
   - 最后登录时间更新

### 运行服务器端测试

```bash
# 在项目根目录下运行
cd testing/login
python test_server_login.py

# 或者使用unittest模块
python -m unittest test_server_login.py

# 运行特定测试方法
python -m unittest test_server_login.ServerLoginTestCase.test_login_success_with_username
```

## 客户端测试 (test_client_login.test.tsx)

### 测试覆盖范围

1. **组件渲染**
   - 页面元素正确渲染
   - 表单字段显示
   - 密码显示/隐藏功能

2. **表单验证**
   - 必填字段验证
   - 手机号格式验证
   - HTML5表单验证

3. **登录流程**
   - 成功登录处理
   - 失败登录处理
   - 网络错误处理
   - 记住我功能

4. **用户交互**
   - 键盘导航
   - Enter键提交
   - 加载状态显示

5. **认证状态**
   - 已认证用户重定向
   - 加载状态显示
   - 错误信息显示和清除

6. **API服务测试**
   - AuthService.login方法
   - AuthService.refreshToken方法
   - 网络错误处理

### 运行客户端测试

```bash
# 安装测试依赖
cd client
npm install --save-dev @testing-library/react @testing-library/jest-dom @testing-library/user-event jest jest-environment-jsdom

# 运行所有测试
npm test testing/login/test_client_login.test.tsx

# 运行测试并查看覆盖率
npm test -- --coverage testing/login/test_client_login.test.tsx

# 监视模式运行测试
npm test -- --watch testing/login/test_client_login.test.tsx
```

## 测试数据

### 服务器端测试用户

测试会自动创建以下测试用户：

- **记录员**: `recorder001` / `recorder123` (13800138001)
- **管理员**: `admin` / `admin123` (13800138002)  
- **医生**: `doctor001` / `doctor123` (13800138003)
- **被禁用用户**: `suspended_user` / `password123` (13800138004)

### 客户端测试Mock数据

客户端测试使用Jest Mock来模拟：
- Next.js路由功能
- AuthService API调用
- AuthProvider认证状态
- 网络请求和响应

## 测试最佳实践

1. **测试隔离**: 每个测试用例都是独立的，使用setUp和tearDown确保测试环境清洁
2. **Mock使用**: 客户端测试大量使用Mock来隔离外部依赖
3. **异步测试**: 正确处理异步操作和等待状态
4. **错误场景**: 充分测试各种错误情况和边界条件
5. **用户体验**: 测试实际用户交互流程和反馈

## 常见问题

### 服务器端测试问题

1. **数据库连接错误**
   ```bash
   # 确保测试配置正确
   export FLASK_ENV=testing
   ```

2. **导入错误**
   ```bash
   # 确保Python路径正确
   export PYTHONPATH=/path/to/server
   ```

### 客户端测试问题

1. **Jest配置错误**
   - 确保jest.config.js配置正确
   - 检查测试环境设置

2. **Mock问题**
   - 确保所有依赖都正确Mock
   - 检查Mock返回值格式

3. **异步测试超时**
   - 使用waitFor正确等待异步操作
   - 增加测试超时时间

## 持续集成

这些测试可以集成到CI/CD流程中：

```yaml
# .github/workflows/test.yml
name: 运行测试
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: 设置Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.9
      - name: 安装Python依赖
        run: |
          cd server
          pip install -r requirements.txt
      - name: 运行服务器端测试
        run: |
          cd testing/login
          python test_server_login.py
      - name: 设置Node.js
        uses: actions/setup-node@v2
        with:
          node-version: 18
      - name: 安装Node.js依赖
        run: |
          cd client
          npm install
      - name: 运行客户端测试
        run: |
          cd client
          npm test testing/login/test_client_login.test.tsx
```