import unittest
import json
import sys
import os

# Add the server directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'server'))

from app import create_app, db
from app.models.user import User, Recorder, Doctor
from werkzeug.security import generate_password_hash
from flask_jwt_extended import decode_token
import re

class ServerLoginTestCase(unittest.TestCase):
    """服务器端登录功能测试用例"""
    
    def setUp(self):
        """测试前准备"""
        self.app = create_app('testing')
        self.app_context = self.app.app_context()
        self.app_context.push()
        self.client = self.app.test_client()
        
        # 创建测试数据库表
        db.create_all()
        
        # 创建测试用户数据
        self._create_test_users()
    
    def tearDown(self):
        """测试后清理"""
        db.session.remove()
        db.drop_all()
        self.app_context.pop()
    
    def _create_test_users(self):
        """创建测试用户数据"""
        # 创建记录员用户
        self.recorder_user = User(
            username='recorder001',
            phone='13800138001',
            password_hash=generate_password_hash('recorder123'),
            role='recorder',
            name='测试记录员'
        )
        db.session.add(self.recorder_user)
        
        # 创建管理员用户
        self.admin_user = User(
            username='admin',
            phone='13800138002',
            password_hash=generate_password_hash('admin123'),
            role='admin',
            name='测试管理员'
        )
        db.session.add(self.admin_user)
        
        # 创建医生用户
        self.doctor_user = User(
            username='doctor001',
            phone='13800138003',
            password_hash=generate_password_hash('doctor123'),
            role='doctor',
            name='测试医生'
        )
        db.session.add(self.doctor_user)
        
        # 创建被禁用的用户
        self.suspended_user = User(
            username='suspended_user',
            phone='13800138004',
            password_hash=generate_password_hash('password123'),
            role='recorder',
            name='被禁用用户',
            status='suspended'
        )
        db.session.add(self.suspended_user)
        
        db.session.commit()
    
    def test_login_success_with_username(self):
        """测试使用用户名成功登录"""
        response = self.client.post('/api/v1/auth/login',
                                  data=json.dumps({
                                      'username': 'recorder001',
                                      'password': 'recorder123'
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        
        # 验证响应结构
        self.assertEqual(data['code'], 200)
        self.assertEqual(data['message'], '登录成功')
        self.assertIn('data', data)
        
        # 验证token
        self.assertIn('access_token', data['data'])
        self.assertIn('refresh_token', data['data'])
        self.assertTrue(data['data']['access_token'])
        self.assertTrue(data['data']['refresh_token'])
        
        # 验证用户信息
        self.assertIn('user', data['data'])
        user_data = data['data']['user']
        self.assertEqual(user_data['username'], 'recorder001')
        self.assertEqual(user_data['name'], '测试记录员')
        self.assertEqual(user_data['role'], 'recorder')
        self.assertEqual(user_data['status'], 'active')
    
    def test_login_success_with_phone(self):
        """测试使用手机号成功登录"""
        response = self.client.post('/api/v1/auth/login',
                                  data=json.dumps({
                                      'username': '13800138001',
                                      'password': 'recorder123'
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['code'], 200)
        self.assertEqual(data['message'], '登录成功')
        
        # 验证用户信息
        user_data = data['data']['user']
        self.assertEqual(user_data['username'], 'recorder001')
    
    def test_login_invalid_username(self):
        """测试用户名不存在"""
        response = self.client.post('/api/v1/auth/login',
                                  data=json.dumps({
                                      'username': 'nonexistent_user',
                                      'password': 'password123'
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 401)
        data = json.loads(response.data)
        self.assertEqual(data['code'], 401)
        self.assertEqual(data['message'], '用户名或密码错误')
    
    def test_login_invalid_password(self):
        """测试密码错误"""
        response = self.client.post('/api/v1/auth/login',
                                  data=json.dumps({
                                      'username': 'recorder001',
                                      'password': 'wrongpassword'
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 401)
        data = json.loads(response.data)
        self.assertEqual(data['code'], 401)
        self.assertEqual(data['message'], '用户名或密码错误')
    
    def test_login_missing_username(self):
        """测试缺少用户名"""
        response = self.client.post('/api/v1/auth/login',
                                  data=json.dumps({
                                      'password': 'password123'
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertEqual(data['code'], 400)
        self.assertEqual(data['message'], '用户名和密码不能为空')
    
    def test_login_missing_password(self):
        """测试缺少密码"""
        response = self.client.post('/api/v1/auth/login',
                                  data=json.dumps({
                                      'username': 'recorder001'
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertEqual(data['code'], 400)
        self.assertEqual(data['message'], '用户名和密码不能为空')
    
    def test_login_empty_credentials(self):
        """测试空凭据"""
        response = self.client.post('/api/v1/auth/login',
                                  data=json.dumps({
                                      'username': '',
                                      'password': ''
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertEqual(data['code'], 400)
        self.assertEqual(data['message'], '用户名和密码不能为空')
    
    def test_login_suspended_user(self):
        """测试被禁用用户登录"""
        response = self.client.post('/api/v1/auth/login',
                                  data=json.dumps({
                                      'username': 'suspended_user',
                                      'password': 'password123'
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 403)
        data = json.loads(response.data)
        self.assertEqual(data['code'], 403)
        self.assertEqual(data['message'], '用户账户已被禁用')
    
    def test_login_different_roles(self):
        """测试不同角色用户登录"""
        # 测试管理员登录
        response = self.client.post('/api/v1/auth/login',
                                  data=json.dumps({
                                      'username': 'admin',
                                      'password': 'admin123'
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['data']['user']['role'], 'admin')
        
        # 测试医生登录
        response = self.client.post('/api/v1/auth/login',
                                  data=json.dumps({
                                      'username': 'doctor001',
                                      'password': 'doctor123'
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['data']['user']['role'], 'doctor')
    
    def test_login_invalid_json(self):
        """测试无效的JSON格式"""
        response = self.client.post('/api/v1/auth/login',
                                  data='invalid json',
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 500)
        data = json.loads(response.data)
        self.assertEqual(data['code'], 500)
        self.assertEqual(data['message'], '服务器内部错误')
    
    def test_login_no_content_type(self):
        """测试缺少Content-Type头"""
        response = self.client.post('/api/v1/auth/login',
                                  data=json.dumps({
                                      'username': 'recorder001',
                                      'password': 'recorder123'
                                  }))
        
        # 应该仍然能处理，但可能会有不同的行为
        self.assertIn(response.status_code, [200, 400, 500])
    
    def test_token_refresh_success(self):
        """测试刷新token成功"""
        # 先登录获取tokens
        login_response = self.client.post('/api/v1/auth/login',
                                        data=json.dumps({
                                            'username': 'recorder001',
                                            'password': 'recorder123'
                                        }),
                                        content_type='application/json')
        
        self.assertEqual(login_response.status_code, 200)
        login_data = json.loads(login_response.data)
        refresh_token = login_data['data']['refresh_token']
        
        # 使用refresh token获取新的access token
        refresh_response = self.client.post('/api/v1/auth/refresh',
                                          headers={'Authorization': f'Bearer {refresh_token}'},
                                          content_type='application/json')
        
        self.assertEqual(refresh_response.status_code, 200)
        refresh_data = json.loads(refresh_response.data)
        self.assertEqual(refresh_data['code'], 200)
        self.assertIn('access_token', refresh_data['data'])
    
    def test_token_refresh_invalid_token(self):
        """测试使用无效的refresh token"""
        response = self.client.post('/api/v1/auth/refresh',
                                  headers={'Authorization': 'Bearer invalid_token'},
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 422)  # JWT decode error
    
    def test_token_refresh_missing_token(self):
        """测试缺少refresh token"""
        response = self.client.post('/api/v1/auth/refresh',
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 401)  # Missing Authorization Header
    
    def test_user_data_completeness(self):
        """测试返回的用户数据完整性"""
        response = self.client.post('/api/v1/auth/login',
                                  data=json.dumps({
                                      'username': 'recorder001',
                                      'password': 'recorder123'
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        user_data = data['data']['user']
        
        # 验证必需字段存在
        required_fields = ['id', 'username', 'name', 'role', 'status', 'created_at']
        for field in required_fields:
            self.assertIn(field, user_data)
        
        # 验证字段类型和格式
        self.assertIsInstance(user_data['id'], int)
        self.assertIsInstance(user_data['username'], str)
        self.assertIsInstance(user_data['name'], str)
        self.assertIn(user_data['role'], ['recorder', 'admin', 'doctor'])
        self.assertIn(user_data['status'], ['active', 'inactive', 'suspended'])
    
    def test_login_updates_last_login(self):
        """测试登录更新最后登录时间"""
        # 获取登录前的用户信息
        user_before = db.session.query(User).filter_by(username='recorder001').first()
        last_login_before = user_before.last_login
        
        # 执行登录
        response = self.client.post('/api/v1/auth/login',
                                  data=json.dumps({
                                      'username': 'recorder001',
                                      'password': 'recorder123'
                                  }),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        
        # 验证最后登录时间已更新
        user_after = db.session.query(User).filter_by(username='recorder001').first()
        self.assertIsNotNone(user_after.last_login)
        if last_login_before:
            self.assertGreater(user_after.last_login, last_login_before)

if __name__ == '__main__':
    unittest.main()