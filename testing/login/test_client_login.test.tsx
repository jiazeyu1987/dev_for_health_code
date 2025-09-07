/**
 * 客户端登录功能单元测试
 * 使用Jest + React Testing Library测试框架
 */

import { render, screen, fireEvent, waitFor } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { useRouter } from 'next/navigation'
import LoginPage from '@/app/login/page'
import { AuthProvider, useAuth } from '@/components/auth-provider'
import { AuthService } from '@/app/api/auth'

// Mock Next.js router
jest.mock('next/navigation', () => ({
  useRouter: jest.fn(),
}))

// Mock AuthService
jest.mock('@/app/api/auth', () => ({
  AuthService: {
    login: jest.fn(),
    refreshToken: jest.fn(),
  },
}))

// Mock auth provider
jest.mock('@/components/auth-provider', () => ({
  useAuth: jest.fn(),
  AuthProvider: ({ children }: { children: React.ReactNode }) => <div>{children}</div>,
}))

// Mock console methods to avoid noise in tests
const originalConsoleError = console.error
const originalConsoleLog = console.log

describe('客户端登录功能测试', () => {
  const mockPush = jest.fn()
  const mockLogin = jest.fn()
  const mockUseAuth = useAuth as jest.MockedFunction<typeof useAuth>
  const mockUseRouter = useRouter as jest.MockedFunction<typeof useRouter>
  const mockAuthServiceLogin = AuthService.login as jest.MockedFunction<typeof AuthService.login>

  beforeEach(() => {
    // Reset all mocks
    jest.clearAllMocks()
    
    // Mock console methods
    console.error = jest.fn()
    console.log = jest.fn()
    
    // Setup default mocks
    mockUseRouter.mockReturnValue({
      push: mockPush,
      replace: jest.fn(),
      back: jest.fn(),
      forward: jest.fn(),
      refresh: jest.fn(),
      prefetch: jest.fn(),
    })
    
    mockUseAuth.mockReturnValue({
      user: null,
      isAuthenticated: false,
      isLoading: false,
      login: mockLogin,
      logout: jest.fn(),
      checkAuthStatus: jest.fn(),
    })
  })

  afterEach(() => {
    // Restore console methods
    console.error = originalConsoleError
    console.log = originalConsoleLog
  })

  describe('登录页面渲染测试', () => {
    test('应该正确渲染登录页面所有元素', () => {
      render(<LoginPage />)
      
      // 验证页面标题和logo
      expect(screen.getByText('健康小助手')).toBeInTheDocument()
      expect(screen.getByText('医疗记录 · 贴心管理')).toBeInTheDocument()
      
      // 验证表单字段
      expect(screen.getByLabelText('手机号码')).toBeInTheDocument()
      expect(screen.getByLabelText('登录密码')).toBeInTheDocument()
      expect(screen.getByRole('checkbox', { name: '7天内自动登录' })).toBeInTheDocument()
      
      // 验证按钮
      expect(screen.getByRole('button', { name: '立即登录' })).toBeInTheDocument()
      expect(screen.getByText('忘记密码?')).toBeInTheDocument()
      
      // 验证测试账号信息
      expect(screen.getByText('测试账号')).toBeInTheDocument()
      expect(screen.getByText('admin / admin123')).toBeInTheDocument()
    })

    test('应该显示密码显示/隐藏切换按钮', () => {
      render(<LoginPage />)
      
      const passwordInput = screen.getByLabelText('登录密码')
      const toggleButton = screen.getByRole('button', { name: '' }) // Eye icon button
      
      // 初始状态密码应该隐藏
      expect(passwordInput).toHaveAttribute('type', 'password')
      
      // 点击切换按钮后密码应该显示
      fireEvent.click(toggleButton)
      expect(passwordInput).toHaveAttribute('type', 'text')
    })
  })

  describe('表单验证测试', () => {
    test('应该要求填写必填字段', async () => {
      const user = userEvent.setup()
      render(<LoginPage />)
      
      const submitButton = screen.getByRole('button', { name: '立即登录' })
      
      // 不填写任何字段直接提交
      await user.click(submitButton)
      
      // HTML5表单验证应该阻止提交
      expect(mockAuthServiceLogin).not.toHaveBeenCalled()
    })

    test('应该验证手机号格式', async () => {
      const user = userEvent.setup()
      render(<LoginPage />)
      
      const phoneInput = screen.getByLabelText('手机号码')
      const passwordInput = screen.getByLabelText('登录密码')
      const submitButton = screen.getByRole('button', { name: '立即登录' })
      
      // 输入无效手机号
      await user.type(phoneInput, '123456')
      await user.type(passwordInput, 'password123')
      
      mockAuthServiceLogin.mockResolvedValue({
        success: false,
        error: '手机号格式不正确'
      })
      
      await user.click(submitButton)
      
      await waitFor(() => {
        expect(screen.getByText('手机号格式不正确')).toBeInTheDocument()
      })
    })
  })

  describe('登录功能测试', () => {
    test('应该成功处理有效登录', async () => {
      const user = userEvent.setup()
      const mockUserData = {
        id: 1,
        username: 'recorder001',
        name: '测试记录员',
        role: 'recorder',
        status: 'active',
        created_at: '2024-01-01T00:00:00Z'
      }
      const mockTokens = {
        access_token: 'mock_access_token',
        refresh_token: 'mock_refresh_token'
      }
      
      mockAuthServiceLogin.mockResolvedValue({
        success: true,
        user: mockUserData,
        tokens: {
          access_token: mockTokens.access_token,
          refresh_token: mockTokens.refresh_token
        }
      })
      
      render(<LoginPage />)
      
      const phoneInput = screen.getByLabelText('手机号码')
      const passwordInput = screen.getByLabelText('登录密码')
      const submitButton = screen.getByRole('button', { name: '立即登录' })
      
      // 输入有效凭据
      await user.type(phoneInput, '13800138001')
      await user.type(passwordInput, 'recorder123')
      await user.click(submitButton)
      
      // 验证API调用
      await waitFor(() => {
        expect(mockAuthServiceLogin).toHaveBeenCalledWith('13800138001', 'recorder123')
      })
      
      // 验证成功后的行为
      await waitFor(() => {
        expect(mockLogin).toHaveBeenCalledWith(
          expect.objectContaining({
            id: mockUserData.id,
            username: mockUserData.username,
            name: mockUserData.name,
            phone: '13800138001',
            workId: mockUserData.username,
            role: mockUserData.role
          }),
          expect.objectContaining({
            accessToken: mockTokens.access_token,
            refreshToken: mockTokens.refresh_token
          }),
          false // rememberMe = false
        )
        expect(mockPush).toHaveBeenCalledWith('/')
      })
    })

    test('应该处理登录失败', async () => {
      const user = userEvent.setup()
      
      mockAuthServiceLogin.mockResolvedValue({
        success: false,
        error: '用户名或密码错误'
      })
      
      render(<LoginPage />)
      
      const phoneInput = screen.getByLabelText('手机号码')
      const passwordInput = screen.getByLabelText('登录密码')
      const submitButton = screen.getByRole('button', { name: '立即登录' })
      
      await user.type(phoneInput, '13800138001')
      await user.type(passwordInput, 'wrongpassword')
      await user.click(submitButton)
      
      await waitFor(() => {
        expect(screen.getByText('用户名或密码错误')).toBeInTheDocument()
      })
      
      expect(mockLogin).not.toHaveBeenCalled()
      expect(mockPush).not.toHaveBeenCalled()
    })

    test('应该处理网络错误', async () => {
      const user = userEvent.setup()
      
      mockAuthServiceLogin.mockRejectedValue(new Error('Network error'))
      
      render(<LoginPage />)
      
      const phoneInput = screen.getByLabelText('手机号码')
      const passwordInput = screen.getByLabelText('登录密码')
      const submitButton = screen.getByRole('button', { name: '立即登录' })
      
      await user.type(phoneInput, '13800138001')
      await user.type(passwordInput, 'password123')
      await user.click(submitButton)
      
      await waitFor(() => {
        expect(screen.getByText('网络错误，请检查网络连接')).toBeInTheDocument()
      })
    })

    test('应该支持记住我功能', async () => {
      const user = userEvent.setup()
      const mockUserData = {
        id: 1,
        username: 'recorder001',
        name: '测试记录员',
        role: 'recorder',
        status: 'active',
        created_at: '2024-01-01T00:00:00Z'
      }
      const mockTokens = {
        access_token: 'mock_access_token',
        refresh_token: 'mock_refresh_token'
      }
      
      mockAuthServiceLogin.mockResolvedValue({
        success: true,
        user: mockUserData,
        tokens: {
          access_token: mockTokens.access_token,
          refresh_token: mockTokens.refresh_token
        }
      })
      
      render(<LoginPage />)
      
      const phoneInput = screen.getByLabelText('手机号码')
      const passwordInput = screen.getByLabelText('登录密码')
      const rememberCheckbox = screen.getByRole('checkbox', { name: '7天内自动登录' })
      const submitButton = screen.getByRole('button', { name: '立即登录' })
      
      await user.type(phoneInput, '13800138001')
      await user.type(passwordInput, 'recorder123')
      await user.click(rememberCheckbox)
      await user.click(submitButton)
      
      await waitFor(() => {
        expect(mockLogin).toHaveBeenCalledWith(
          expect.any(Object),
          expect.any(Object),
          true // rememberMe = true
        )
      })
    })
  })

  describe('加载状态测试', () => {
    test('应该在提交时显示加载状态', async () => {
      const user = userEvent.setup()
      
      // 创建一个永远pending的Promise来模拟加载状态
      let resolveLogin: (value: any) => void
      const loginPromise = new Promise((resolve) => {
        resolveLogin = resolve
      })
      mockAuthServiceLogin.mockReturnValue(loginPromise)
      
      render(<LoginPage />)
      
      const phoneInput = screen.getByLabelText('手机号码')
      const passwordInput = screen.getByLabelText('登录密码')
      const submitButton = screen.getByRole('button', { name: '立即登录' })
      
      await user.type(phoneInput, '13800138001')
      await user.type(passwordInput, 'password123')
      await user.click(submitButton)
      
      // 验证加载状态
      expect(screen.getByText('登录中...')).toBeInTheDocument()
      expect(submitButton).toBeDisabled()
      
      // 清理 - 解决promise
      resolveLogin!({
        success: true,
        user: { id: 1, username: 'test', name: 'Test', role: 'recorder', status: 'active', created_at: '2024-01-01' },
        tokens: { access_token: 'token', refresh_token: 'refresh' }
      })
    })
  })

  describe('认证状态处理测试', () => {
    test('已认证用户应该重定向到主页', () => {
      mockUseAuth.mockReturnValue({
        user: { id: 1, username: 'test', name: 'Test', phone: '123', workId: '123', role: 'recorder', avatar: '', status: 'active', created_at: '2024-01-01' },
        isAuthenticated: true,
        isLoading: false,
        login: mockLogin,
        logout: jest.fn(),
        checkAuthStatus: jest.fn(),
      })
      
      render(<LoginPage />)
      
      expect(mockPush).toHaveBeenCalledWith('/')
    })

    test('认证状态加载中应该显示加载界面', () => {
      mockUseAuth.mockReturnValue({
        user: null,
        isAuthenticated: false,
        isLoading: true,
        login: mockLogin,
        logout: jest.fn(),
        checkAuthStatus: jest.fn(),
      })
      
      render(<LoginPage />)
      
      expect(screen.getByText('正在检查登录状态...')).toBeInTheDocument()
      expect(screen.getByText('健康小助手')).toBeInTheDocument()
    })
  })

  describe('用户交互测试', () => {
    test('应该支持键盘导航', async () => {
      const user = userEvent.setup()
      
      render(<LoginPage />)
      
      const phoneInput = screen.getByLabelText('手机号码')
      const passwordInput = screen.getByLabelText('登录密码')
      const submitButton = screen.getByRole('button', { name: '立即登录' })
      
      // Tab导航测试
      await user.tab()
      expect(phoneInput).toHaveFocus()
      
      await user.tab()
      expect(passwordInput).toHaveFocus()
      
      // 可以继续tab到其他元素
      await user.tab()
      // 应该聚焦到密码显示/隐藏按钮或其他可聚焦元素
    })

    test('应该支持Enter键提交', async () => {
      const user = userEvent.setup()
      
      mockAuthServiceLogin.mockResolvedValue({
        success: true,
        user: { id: 1, username: 'test', name: 'Test', role: 'recorder', status: 'active', created_at: '2024-01-01' },
        tokens: { access_token: 'token', refresh_token: 'refresh' }
      })
      
      render(<LoginPage />)
      
      const phoneInput = screen.getByLabelText('手机号码')
      const passwordInput = screen.getByLabelText('登录密码')
      
      await user.type(phoneInput, '13800138001')
      await user.type(passwordInput, 'password123')
      
      // 在密码字段按Enter键
      await user.type(passwordInput, '{enter}')
      
      expect(mockAuthServiceLogin).toHaveBeenCalled()
    })
  })

  describe('错误处理测试', () => {
    test('应该正确显示和清除错误信息', async () => {
      const user = userEvent.setup()
      
      // 第一次登录失败
      mockAuthServiceLogin.mockResolvedValueOnce({
        success: false,
        error: '用户名或密码错误'
      })
      
      render(<LoginPage />)
      
      const phoneInput = screen.getByLabelText('手机号码')
      const passwordInput = screen.getByLabelText('登录密码')
      const submitButton = screen.getByRole('button', { name: '立即登录' })
      
      await user.type(phoneInput, '13800138001')
      await user.type(passwordInput, 'wrongpassword')
      await user.click(submitButton)
      
      // 错误信息应该显示
      await waitFor(() => {
        expect(screen.getByText('用户名或密码错误')).toBeInTheDocument()
      })
      
      // 修改输入并重新提交 - 成功
      mockAuthServiceLogin.mockResolvedValueOnce({
        success: true,
        user: { id: 1, username: 'test', name: 'Test', role: 'recorder', status: 'active', created_at: '2024-01-01' },
        tokens: { access_token: 'token', refresh_token: 'refresh' }
      })
      
      await user.clear(passwordInput)
      await user.type(passwordInput, 'correctpassword')
      await user.click(submitButton)
      
      // 错误信息应该清除
      await waitFor(() => {
        expect(screen.queryByText('用户名或密码错误')).not.toBeInTheDocument()
      })
    })
  })
})

// AuthService 单独测试
describe('AuthService API测试', () => {
  const originalFetch = global.fetch
  
  beforeEach(() => {
    global.fetch = jest.fn()
  })
  
  afterEach(() => {
    global.fetch = originalFetch
  })

  describe('login方法测试', () => {
    test('应该正确调用登录API', async () => {
      const mockResponse = {
        code: 200,
        message: '登录成功',
        data: {
          access_token: 'mock_access_token',
          refresh_token: 'mock_refresh_token',
          user: {
            id: 1,
            username: 'recorder001',
            name: '测试记录员',
            role: 'recorder',
            status: 'active',
            created_at: '2024-01-01T00:00:00Z'
          }
        }
      }
      
      ;(global.fetch as jest.Mock).mockResolvedValue({
        json: () => Promise.resolve(mockResponse)
      })
      
      const result = await AuthService.login('13800138001', 'password123')
      
      expect(global.fetch).toHaveBeenCalledWith(
        'http://localhost:5000/api/v1/auth/login',
        {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({
            username: '13800138001',
            password: 'password123',
          }),
        }
      )
      
      expect(result).toEqual({
        success: true,
        user: mockResponse.data.user,
        tokens: {
          access_token: mockResponse.data.access_token,
          refresh_token: mockResponse.data.refresh_token,
        }
      })
    })

    test('应该处理API错误响应', async () => {
      const mockResponse = {
        code: 401,
        message: '用户名或密码错误'
      }
      
      ;(global.fetch as jest.Mock).mockResolvedValue({
        json: () => Promise.resolve(mockResponse)
      })
      
      const result = await AuthService.login('13800138001', 'wrongpassword')
      
      expect(result).toEqual({
        success: false,
        error: '用户名或密码错误'
      })
    })

    test('应该处理网络错误', async () => {
      ;(global.fetch as jest.Mock).mockRejectedValue(new Error('Network error'))
      
      const result = await AuthService.login('13800138001', 'password123')
      
      expect(result).toEqual({
        success: false,
        error: '网络错误，请检查网络连接'
      })
    })
  })

  describe('refreshToken方法测试', () => {
    test('应该正确调用刷新token API', async () => {
      const mockResponse = {
        code: 200,
        data: {
          access_token: 'new_access_token'
        }
      }
      
      ;(global.fetch as jest.Mock).mockResolvedValue({
        json: () => Promise.resolve(mockResponse)
      })
      
      const result = await AuthService.refreshToken('refresh_token')
      
      expect(global.fetch).toHaveBeenCalledWith(
        'http://localhost:5000/api/v1/auth/refresh',
        {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': 'Bearer refresh_token',
          },
        }
      )
      
      expect(result).toEqual({
        success: true,
        access_token: 'new_access_token'
      })
    })
  })
})