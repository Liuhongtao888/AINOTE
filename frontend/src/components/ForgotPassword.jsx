import React, { useState } from 'react';
import { Form, Input, Button, Card, Typography, message, Row, Col, Progress } from 'antd';
import { MailOutlined, LockOutlined } from '@ant-design/icons';
import { Link, useNavigate } from 'react-router-dom';
import api from '../utils/api';

const { Title } = Typography;

const ForgotPassword = () => {
  const [loading, setLoading] = useState(false);
  const [step, setStep] = useState(1);
  const [email, setEmail] = useState('');
  const [verificationCode, setVerificationCode] = useState('');
  const [countdown, setCountdown] = useState(0);
  const navigate = useNavigate();

  const handleSendCode = async (values) => {
    setLoading(true);
    setEmail(values.email);
    try {
      await api.post('/auth/forgot-password', { email: values.email });
      message.success('验证码已发送到您的邮箱');
      setStep(2);
      startCountdown();
    } catch (error) {
      message.error(error.response?.data?.detail || '发送失败，请稍后重试');
    } finally {
      setLoading(false);
    }
  };

  const handleVerifyCode = async (values) => {
    setLoading(true);
    setVerificationCode(values.verification_code);
    try {
      await api.post('/auth/verify-code', { 
        email, 
        verification_code: values.verification_code 
      });
      message.success('验证码验证成功');
      setStep(3);
    } catch (error) {
      message.error(error.response?.data?.detail || '验证码错误或已过期');
    } finally {
      setLoading(false);
    }
  };

  const handleResetPassword = async (values) => {
    setLoading(true);
    try {
      await api.post('/auth/reset-password', { 
        email, 
        verification_code: verificationCode, 
        new_password: values.new_password 
      });
      message.success('密码重置成功，请登录');
      navigate('/login');
    } catch (error) {
      message.error(error.response?.data?.detail || '密码重置失败，请稍后重试');
    } finally {
      setLoading(false);
    }
  };

  const startCountdown = () => {
    setCountdown(60);
    const timer = setInterval(() => {
      setCountdown(prev => {
        if (prev <= 1) {
          clearInterval(timer);
          return 0;
        }
        return prev - 1;
      });
    }, 1000);
  };

  const handleResendCode = () => {
    if (countdown === 0) {
      handleSendCode({ email });
    }
  };

  return (
    <Row justify="center" align="middle" style={{ minHeight: 'calc(100vh - 160px)' }}>
      <Col xs={24} sm={16} md={12} lg={8} xl={6}>
        <Card className="forgot-password-card">
          <div style={{ textAlign: 'center', marginBottom: 24 }}>
            <Title level={2}>忘记密码</Title>
            <Progress 
              percent={(step / 3) * 100} 
              strokeColor={{ '0%': '#52c41a', '100%': '#1890ff' }} 
              style={{ margin: '20px 0' }} 
              showInfo={false}
            />
          </div>
          
          {step === 1 && (
            <Form
              name="forgot-password-step1"
              onFinish={handleSendCode}
            >
              <Form.Item
                name="email"
                rules={[
                  { required: true, message: '请输入邮箱!' },
                  { type: 'email', message: '请输入有效的邮箱地址!' }
                ]}
              >
                <Input prefix={<MailOutlined />} placeholder="注册邮箱" />
              </Form.Item>
              <Form.Item>
                <div style={{ textAlign: 'right' }}>
                  <Link to="/login">返回登录</Link>
                </div>
              </Form.Item>
              <Form.Item>
                <Button type="primary" htmlType="submit" loading={loading} block>
                  发送验证码
                </Button>
              </Form.Item>
            </Form>
          )}

          {step === 2 && (
            <Form
              name="forgot-password-step2"
              onFinish={handleVerifyCode}
            >
              <Form.Item
                name="verification_code"
                rules={[{ required: true, message: '请输入验证码!' }]}
              >
                <Input placeholder="验证码" />
              </Form.Item>
              <Form.Item>
                <div style={{ textAlign: 'right', marginBottom: 16 }}>
                  <Button 
                    type="text" 
                    disabled={countdown > 0} 
                    onClick={handleResendCode}
                  >
                    {countdown > 0 ? `${countdown}秒后重新发送` : '重新发送验证码'}
                  </Button>
                </div>
              </Form.Item>
              <Form.Item>
                <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                  <Button type="default" onClick={() => setStep(1)}>
                    返回
                  </Button>
                  <Button type="primary" htmlType="submit" loading={loading}>
                    下一步
                  </Button>
                </div>
              </Form.Item>
            </Form>
          )}

          {step === 3 && (
            <Form
              name="forgot-password-step3"
              onFinish={handleResetPassword}
            >
              <Form.Item
                name="new_password"
                rules={[
                  { required: true, message: '请输入新密码!' },
                  { min: 6, max: 50, message: '密码长度在6到50个字符之间!' }
                ]}
                hasFeedback
              >
                <Input.Password prefix={<LockOutlined />} placeholder="新密码" />
              </Form.Item>
              <Form.Item
                name="confirm_new_password"
                dependencies={['new_password']}
                rules={[
                  { required: true, message: '请确认新密码!' },
                  ({ getFieldValue }) => ({
                    validator(_, value) {
                      if (!value || getFieldValue('new_password') === value) {
                        return Promise.resolve();
                      }
                      return Promise.reject(new Error('两次输入的密码不一致!'));
                    },
                  }),
                ]}
                hasFeedback
              >
                <Input.Password prefix={<LockOutlined />} placeholder="确认新密码" />
              </Form.Item>
              <Form.Item>
                <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                  <Button type="default" onClick={() => setStep(2)}>
                    返回
                  </Button>
                  <Button type="primary" htmlType="submit" loading={loading}>
                    重置密码
                  </Button>
                </div>
              </Form.Item>
            </Form>
          )}
        </Card>
      </Col>
    </Row>
  );
};

export default ForgotPassword;