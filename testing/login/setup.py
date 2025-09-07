#!/usr/bin/env python3
"""
测试环境设置脚本
用于配置Python测试环境和依赖
"""

import os
import sys
import unittest
from pathlib import Path

def setup_test_environment():
    """设置测试环境"""
    # 获取项目根目录
    project_root = Path(__file__).parent.parent.parent
    server_path = project_root / 'server'
    
    # 添加服务器路径到Python路径
    if str(server_path) not in sys.path:
        sys.path.insert(0, str(server_path))
    
    # 设置环境变量
    os.environ['FLASK_ENV'] = 'testing'
    os.environ['TESTING'] = 'true'
    
    print(f"测试环境已设置")
    print(f"项目根目录: {project_root}")
    print(f"服务器路径: {server_path}")
    print(f"Python路径: {sys.path[0]}")

def run_server_tests():
    """运行服务器端测试"""
    setup_test_environment()
    
    # 导入测试模块
    try:
        from test_server_login import ServerLoginTestCase
        
        # 创建测试套件
        loader = unittest.TestLoader()
        suite = loader.loadTestsFromTestCase(ServerLoginTestCase)
        
        # 运行测试
        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)
        
        # 返回测试结果
        return result.wasSuccessful()
        
    except ImportError as e:
        print(f"导入错误: {e}")
        print("请确保服务器依赖已正确安装")
        return False
    except Exception as e:
        print(f"测试运行错误: {e}")
        return False

def check_dependencies():
    """检查测试依赖"""
    required_modules = [
        'flask',
        'flask_sqlalchemy',
        'flask_jwt_extended',
        'werkzeug',
    ]
    
    missing_modules = []
    for module in required_modules:
        try:
            __import__(module.replace('_', '.'))
            print(f"[OK] {module}")
        except ImportError:
            missing_modules.append(module)
            print(f"[FAIL] {module}")
    
    if missing_modules:
        print(f"\n缺少依赖模块: {', '.join(missing_modules)}")
        print("请运行: pip install -r ../../server/requirements.txt")
        return False
    
    print("\n所有依赖模块已安装")
    return True

if __name__ == '__main__':
    print("="*50)
    print("登录功能测试环境设置")
    print("="*50)
    
    # 检查依赖
    if not check_dependencies():
        sys.exit(1)
    
    # 运行测试
    print("\n" + "="*50)
    print("开始运行服务器端测试")
    print("="*50)
    
    success = run_server_tests()
    
    if success:
        print("\n[OK] 所有测试通过!")
        sys.exit(0)
    else:
        print("\n[FAIL] 部分测试失败!")
        sys.exit(1)