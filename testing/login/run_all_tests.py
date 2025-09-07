#!/usr/bin/env python3
"""
完整的测试运行脚本，包括服务器端和客户端测试
"""

import os
import sys
import subprocess
from pathlib import Path

def run_server_tests():
    """运行服务器端测试"""
    print("="*50)
    print("运行服务器端登录测试")
    print("="*50)
    
    # 设置项目路径
    project_root = Path(__file__).parent.parent.parent
    server_path = project_root / 'server'
    
    # 添加服务器路径到Python路径
    if str(server_path) not in sys.path:
        sys.path.insert(0, str(server_path))
    
    # 设置环境变量
    os.environ['FLASK_ENV'] = 'testing'
    os.environ['TESTING'] = 'true'
    
    try:
        import unittest
        from test_server_login import ServerLoginTestCase
        
        print(f"服务器路径: {server_path}")
        print("测试模块导入成功\n")
        
        # 运行测试
        loader = unittest.TestLoader()
        suite = loader.loadTestsFromTestCase(ServerLoginTestCase)
        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)
        
        success = result.wasSuccessful()
        print(f"\n服务器端测试结果:")
        print(f"- 运行测试: {result.testsRun}")
        print(f"- 失败: {len(result.failures)}")
        print(f"- 错误: {len(result.errors)}")
        print(f"- 成功: {'是' if success else '否'}")
        
        return success
        
    except Exception as e:
        print(f"服务器端测试运行错误: {e}")
        import traceback
        traceback.print_exc()
        return False

def check_client_test_setup():
    """检查客户端测试环境"""
    print("="*50)
    print("检查客户端测试环境")
    print("="*50)
    
    client_path = Path(__file__).parent.parent.parent / 'client'
    
    # 检查必要文件
    required_files = [
        'package.json',
        'tsconfig.json',
        'next.config.mjs',
    ]
    
    missing_files = []
    for file in required_files:
        file_path = client_path / file
        if file_path.exists():
            print(f"[OK] {file}")
        else:
            print(f"[MISSING] {file}")
            missing_files.append(file)
    
    # 检查测试文件
    test_file = Path(__file__).parent / 'test_client_login.test.tsx'
    if test_file.exists():
        print(f"[OK] 客户端测试文件")
    else:
        print(f"[MISSING] 客户端测试文件")
        missing_files.append("test_client_login.test.tsx")
    
    if missing_files:
        print(f"\n缺少文件: {', '.join(missing_files)}")
        return False
    
    print("\n客户端测试环境检查完成")
    return True

def run_client_tests():
    """运行客户端测试（如果可能的话）"""
    print("="*50)
    print("客户端测试说明")
    print("="*50)
    
    print("客户端测试需要以下步骤:")
    print("1. 确保Node.js和npm已安装")
    print("2. 在client目录安装测试依赖:")
    print("   cd client")
    print("   npm install --save-dev @testing-library/react @testing-library/jest-dom @testing-library/user-event")
    print("   npm install --save-dev jest jest-environment-jsdom")
    print("3. 配置package.json添加测试脚本:")
    print('   "test": "jest"')
    print("4. 运行测试:")
    print("   npm test")
    
    # 尝试检查npm是否可用
    try:
        result = subprocess.run(['npm', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"\n[OK] npm版本: {result.stdout.strip()}")
            
            # 检查客户端目录
            client_path = Path(__file__).parent.parent.parent / 'client'
            if (client_path / 'node_modules').exists():
                print("[OK] node_modules目录存在")
            else:
                print("[INFO] 需要运行 npm install")
        else:
            print("\n[WARN] npm不可用")
    except Exception:
        print("\n[WARN] npm不可用")
    
    return True

def main():
    """主函数"""
    print("登录功能测试套件")
    print("="*50)
    
    server_success = run_server_tests()
    client_setup_ok = check_client_test_setup()
    client_info = run_client_tests()
    
    print("\n" + "="*50)
    print("测试总结")
    print("="*50)
    print(f"服务器端测试: {'通过' if server_success else '失败'}")
    print(f"客户端测试环境: {'就绪' if client_setup_ok else '需要设置'}")
    print(f"客户端测试文件: 已创建")
    
    if server_success and client_setup_ok:
        print("\n[OK] 测试环境设置完成!")
        return True
    else:
        print("\n[WARN] 部分测试或环境需要修复")
        return False

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)