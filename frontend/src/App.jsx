import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link, Navigate } from 'react-router-dom';
import { Layout, Menu, Typography, Row, Col, Button } from 'antd';
import { BookOutlined, SearchOutlined, DatabaseOutlined, UserOutlined, LogoutOutlined } from '@ant-design/icons';
import CorpusSearch from './components/CorpusSearch';
import CorpusManagement from './components/CorpusManagement';
import Login from './components/Login';

import { AuthProvider, useAuth } from './contexts/AuthContext';
import './App.css';

const { Header, Content, Footer } = Layout;
const { Title } = Typography;

// 受保护路由组件
const ProtectedRoute = ({ children }) => {
  const { isAuthenticated } = useAuth();
  if (!isAuthenticated) {
    return <Navigate to="/login" replace />;
  }
  return children;
};

// 头部组件
const AppHeader = () => {
  const { isAuthenticated, user, logout } = useAuth();
  
  return (
    <Header className="app-header">
      <div className="logo">
        <BookOutlined className="logo-icon" />
        <span className="logo-text">中国生态美学国际传播语料库</span>
      </div>
      <Menu theme="dark" mode="horizontal" defaultSelectedKeys={['search']}>
        <Menu.Item key="search" icon={<SearchOutlined />}>
          <Link to="/">语料查询</Link>
        </Menu.Item>
        <Menu.Item key="management" icon={<DatabaseOutlined />}>
          <Link to="/management">语料管理</Link>
        </Menu.Item>
        {isAuthenticated ? (
          <Menu.Item key="logout" icon={<LogoutOutlined />}>
            <Button type="text" onClick={logout} style={{ color: '#fff' }}>
              退出登录
            </Button>
          </Menu.Item>
        ) : (
          <Menu.Item key="login" icon={<UserOutlined />}>
            <Link to="/login">登录</Link>
          </Menu.Item>
        )}
      </Menu>
    </Header>
  );
};

function App() {

  return (
    <AuthProvider>
      <Router>
        <Layout className="app-layout">
          <AppHeader />
          <Content className="app-content">
            <div className="container">
              <Routes>
                <Route path="/" element={<CorpusSearch />} />
                <Route path="/management" element={<ProtectedRoute><CorpusManagement /></ProtectedRoute>} />
                <Route path="/login" element={<Login />} />
              </Routes>
            </div>
          </Content>
          <Footer className="app-footer">
            <Row justify="center" align="middle">
              <Col>
                <p>中国生态美学国际传播语料库 ©2026</p>
              </Col>
            </Row>
          </Footer>
        </Layout>
      </Router>
    </AuthProvider>
  );
}

export default App;