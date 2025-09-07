# 客户端测试依赖安装指南

为了运行客户端测试，请在客户端目录执行以下命令:

## 安装测试依赖

```bash
cd client
npm install --save-dev @testing-library/react @testing-library/jest-dom @testing-library/user-event jest jest-environment-jsdom
```

## 更新package.json

在 `client/package.json` 的 `scripts` 部分添加:

```json
{
  "scripts": {
    "build": "next build",
    "dev": "next dev", 
    "lint": "next lint",
    "start": "next start",
    "test": "jest",
    "test:watch": "jest --watch",
    "test:coverage": "jest --coverage"
  }
}
```

## 运行测试

```bash
# 运行所有测试
npm test

# 监视模式
npm run test:watch

# 生成覆盖率报告
npm run test:coverage

# 运行特定测试文件
npm test testing/login/test_client_login.test.tsx
```

## 测试配置文件

测试配置文件已经在 `testing/login/` 目录中创建：
- `jest.config.js` - Jest配置
- `jest.setup.js` - 测试环境设置

## 解决常见问题

如果遇到模块解析问题，确保：
1. `@/` 路径别名正确配置
2. Next.js版本兼容
3. TypeScript配置正确

如果遇到测试环境问题，可能需要安装额外依赖：
```bash
npm install --save-dev @babel/core @babel/preset-env @babel/preset-react @babel/preset-typescript
```