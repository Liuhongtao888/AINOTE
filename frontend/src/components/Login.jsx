import React, { useState } from 'react';
import { Form, Input, Button, Card, Typography, message, Row, Col } from 'antd';
import { UserOutlined, LockOutlined } from '@ant-design/icons';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import api from '../utils/api';

const { Title } = Typography;

const Login = () => {
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();
  const { login, isAuthenticated } = useAuth();

  // 监听认证状态变化，当变为true时导航到管理页面
  React.useEffect(() => {
    if (isAuthenticated) {
      navigate('/management');
    }
  }, [isAuthenticated, navigate]);

  const handleLogin = async (values) => {
    setLoading(true);
    try {
      const response = await api.post('/auth/token', new URLSearchParams(values), {
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded'
        }
      });
      
      // 使用AuthContext的login函数更新全局状态
      login({ username: values.username }, response.data.access_token);
      
      message.success('登录成功');
    } catch (error) {
      message.error(error.response?.data?.detail || '登录失败，请检查用户名和密码');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Row justify="center" align="middle" style={{ minHeight: 'calc(100vh - 160px)' }}>
      <Col xs={24} sm={16} md={12} lg={8} xl={6}>
        <Card className="login-card">
          <div style={{ textAlign: 'center', marginBottom: 24 }}>
            <Title level={2}>登录</Title>
            <p>中国生态美学国际传播语料库</p>
          </div>
          <Form
            name="login"
            onFinish={handleLogin}
            initialValues={{ remember: true }}
          >
            <Form.Item
              name="username"
              rules={[{ required: true, message: '请输入用户名!' }]}
            >
              <Input prefix={<UserOutlined />} placeholder="用户名" />
            </Form.Item>
            <Form.Item
              name="password"
              rules={[{ required: true, message: '请输入密码!' }]}
            >
              <Input.Password prefix={<LockOutlined />} placeholder="密码" />
            </Form.Item>

            <Form.Item>
              <Button type="primary" htmlType="submit" loading={loading} block>
                登录
              </Button>
            </Form.Item>
          </Form>
        </Card>
      </Col>
    </Row>
  );
};

export default Login;