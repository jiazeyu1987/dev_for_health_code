#!/usr/bin/env python3
"""
简化的测试运行脚本，直接运行服务器端测试
"""

import os
import sys
from pathlib import Path

# 设置项目路径
project_root = Path(__file__).parent.parent.parent
server_path = project_root / 'server'

# 添加服务器路径到Python路径
if str(server_path) not in sys.path:
    sys.path.insert(0, str(server_path))

# 设置环境变量
os.environ['FLASK_ENV'] = 'testing'
os.environ['TESTING'] = 'true'

if __name__ == '__main__':
    import unittest
    
    print("正在运行服务器端登录测试...")
    print(f"服务器路径: {server_path}")
    
    try:
        # 尝试运行基本的导入测试
        from test_server_login import ServerLoginTestCase
        print("测试模块导入成功")
        
        # 运行测试
        loader = unittest.TestLoader()
        suite = loader.loadTestsFromTestCase(ServerLoginTestCase)
        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)
        
        if result.wasSuccessful():
            print("\n所有测试通过!")
        else:
            print(f"\n测试失败: {len(result.failures)} 个失败, {len(result.errors)} 个错误")
            
    except Exception as e:
        print(f"测试运行错误: {e}")
        print(f"错误类型: {type(e)}")
        import traceback
        traceback.print_exc()