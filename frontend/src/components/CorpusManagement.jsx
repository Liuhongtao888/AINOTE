import React, { useState } from 'react';
import { Form, Input, Select, DatePicker, Button, Table, Modal, message, Tabs, Space, Tag, Row, Col, Upload, Divider } from 'antd';
import { PlusOutlined, EditOutlined, DeleteOutlined, SaveOutlined, CloseOutlined, PlusCircleOutlined } from '@ant-design/icons';
import api from '../utils/api';

const { Option } = Select;
const { TabPane } = Tabs;

function CorpusManagement() {
  const [form] = Form.useForm();
  const [corpora, setCorpora] = useState([]);
  const [loading, setLoading] = useState(false);
  const [isModalVisible, setIsModalVisible] = useState(false);
  const [modalType, setModalType] = useState('add'); // 'add' 或 'edit'
  const [currentCorpus, setCurrentCorpus] = useState(null);
  const [formContent, setFormContent] = useState([{ language: 'zh', content: '' }]);

  // 组件加载时获取语料列表
  React.useEffect(() => {
    fetchCorpora();
  }, []);

  // 语言选项
  const languageOptions = [
    { value: 'zh', label: '中文' },
    { value: 'en', label: '英文' },
    { value: 'ja', label: '日文' },
    { value: 'ko', label: '韩文' },
    { value: 'fr', label: '法文' },
    { value: 'de', label: '德文' }
  ];

  // 分类选项
  const categoryOptions = [
    { value: '理论研究', label: '理论研究' },
    { value: '实践案例', label: '实践案例' },
    { value: '政策文件', label: '政策文件' },
    { value: '媒体报道', label: '媒体报道' },
    { value: '学术论文', label: '学术论文' },
    { value: '其他', label: '其他' }
  ];

  // 表格列定义
  const columns = [
    {
      title: '标题',
      dataIndex: 'title',
      key: 'title',
      ellipsis: true,
      width: 200
    },
    {
      title: '作者',
      dataIndex: 'author',
      key: 'author',
      ellipsis: true,
      width: 100
    },
    {
      title: '分类',
      dataIndex: 'category',
      key: 'category',
      ellipsis: true,
      width: 100
    },
    {
      title: '语言',
      dataIndex: 'language_types',
      key: 'language',
      render: (languages) => languages.map(lang => (
        <Tag key={lang}>{languageOptions.find(opt => opt.value === lang)?.label || lang}</Tag>
      )),
      width: 150
    },
    {
      title: '日期',
      dataIndex: 'date',
      key: 'date',
      render: (date) => date ? new Date(date).toLocaleDateString() : '未知',
      width: 100
    },
    {
      title: '操作',
      key: 'action',
      width: 150,
      render: (_, record) => (
        <Space size="middle">
          <Button type="link" size="small" icon={<EditOutlined />} onClick={() => handleEdit(record)}>
            编辑
          </Button>
          <Button type="link" size="small" danger icon={<DeleteOutlined />} onClick={() => handleDelete(record.id)}>
            删除
          </Button>
        </Space>
      )
    }
  ];

  // 获取语料列表
  const fetchCorpora = async () => {
    try {
      setLoading(true);
      const response = await api.get('/corpus', { params: { skip: 0, limit: 100 } });
      setCorpora(response.data);
    } catch (error) {
      console.error('获取语料列表失败:', error);
      message.error('获取语料列表失败');
    } finally {
      setLoading(false);
    }
  };

  // 打开模态框
  const showModal = (type, corpus = null) => {
    setModalType(type);
    setCurrentCorpus(corpus);
    
    if (type === 'edit' && corpus) {
      // 设置表单数据
      form.setFieldsValue({
        title: corpus.title,
        author: corpus.author,
        source: corpus.source,
        date: corpus.date ? new Date(corpus.date) : null,
        category: corpus.category,
        keywords: corpus.keywords?.join(','),
        medium: corpus.medium,
        region: corpus.region,
        tags: corpus.tags?.map(tag => tag.name).join(',')
      });
      // 设置多语种内容
      setFormContent(corpus.contents || []);
    } else {
      // 重置表单
      form.resetFields();
      setFormContent([{ language: 'zh', content: '' }]);
    }
    
    setIsModalVisible(true);
  };

  // 关闭模态框
  const handleCancel = () => {
    setIsModalVisible(false);
  };

  // 添加语料
  const handleAddCorpus = async (values) => {
    try {
      setLoading(true);
      
      // 处理关键词
      const keywords = values.keywords?.split(',').map(k => k.trim()).filter(Boolean) || [];
      
      // 处理语言类型
      const language_types = formContent.map(content => content.language);
      


      const data = {
        title: values.title,
        author: values.author,
        source: values.source,
        date: values.date ? values.date.toISOString() : null,
        category: values.category,
        keywords: keywords,
        language_types: language_types,
        medium: values.medium,
        region: values.region,
        contents: formContent,
        tags: values.tags?.split(',').map(t => t.trim()).filter(Boolean) || []
      };

      const response = await api.post('/corpus', data);
      // 使用函数式更新确保使用最新的corpora状态
      setCorpora(prevCorpora => [...prevCorpora, response.data]);
      message.success('添加成功');
      setIsModalVisible(false);
    } catch (error) {
      console.error('添加失败:', error);
      message.error('添加失败');
    } finally {
      setLoading(false);
    }
  };

  // 编辑语料
  const handleEditCorpus = async (values) => {
    try {
      setLoading(true);
      
      // 处理关键词
      const keywords = values.keywords?.split(',').map(k => k.trim()).filter(Boolean) || [];
      
      // 处理语言类型
      const language_types = formContent.map(content => content.language);
      


      const data = {
        title: values.title,
        author: values.author,
        source: values.source,
        date: values.date ? values.date.toISOString() : null,
        category: values.category,
        keywords: keywords,
        language_types: language_types,
        medium: values.medium,
        region: values.region,
        contents: formContent,
        tags: values.tags?.split(',').map(t => t.trim()).filter(Boolean) || []
      };

      console.log('编辑语料请求数据:', data);
      const response = await api.put(`/corpus/${currentCorpus.id}`, data);
      console.log('编辑语料响应:', response);
      // 使用函数式更新确保使用最新的corpora状态
      setCorpora(prevCorpora => prevCorpora.map(corpus => 
        corpus.id === currentCorpus.id ? response.data : corpus
      ));
      message.success('编辑成功');
      setIsModalVisible(false);
    } catch (error) {
      console.error('编辑失败:', error);
      console.error('错误详情:', error.response?.data);
      console.error('错误状态:', error.response?.status);
      message.error(`编辑失败: ${error.response?.data?.detail || '未知错误'}`);
    } finally {
      setLoading(false);
    }
  };

  // 删除语料
  const handleDelete = async (id) => {
    try {
      await api.delete(`/corpus/${id}`);
      // 使用函数式更新确保使用最新的corpora状态
      setCorpora(prevCorpora => prevCorpora.filter(corpus => corpus.id !== id));
      message.success('删除成功');
    } catch (error) {
      console.error('删除失败:', error);
      message.error('删除失败');
    }
  };

  // 处理编辑
  const handleEdit = (record) => {
    showModal('edit', record);
  };

  // 添加内容语言
  const addContentLanguage = () => {
    setFormContent([...formContent, { language: 'en', content: '' }]);
  };

  // 删除内容语言
  const removeContentLanguage = (index) => {
    if (formContent.length > 1) {
      setFormContent(formContent.filter((_, i) => i !== index));
    }
  };

  // 表单提交
  const handleFormSubmit = () => {
    form.validateFields().then(values => {
      if (modalType === 'add') {
        handleAddCorpus(values);
      } else {
        handleEditCorpus(values);
      }
    }).catch(info => {
      console.log('表单验证失败:', info);
    });
  };

  return (
    <div className="corpus-management">
      <Row justify="space-between" align="middle" style={{ marginBottom: 24 }}>
        <h2>语料管理</h2>
        <Button type="primary" icon={<PlusOutlined />} onClick={() => showModal('add')}>
          添加语料
        </Button>
      </Row>

      <Table
        columns={columns}
        dataSource={corpora}
        rowKey="id"
        loading={loading}
        pagination={{ pageSize: 10 }}
      />

      <Modal
        title={modalType === 'add' ? '添加语料' : '编辑语料'}
        open={isModalVisible}
        onCancel={handleCancel}
        footer={[
          <Button key="back" onClick={handleCancel} icon={<CloseOutlined />}>
            取消
          </Button>,
          <Button key="submit" type="primary" onClick={handleFormSubmit} loading={loading} icon={<SaveOutlined />}>
            保存
          </Button>
        ]}
        width={800}
      >
        <Form
          form={form}
          layout="vertical"
        >
          <Row gutter={16}>
            <Col span={24}>
              <Form.Item name="title" label="标题" rules={[{ required: true, message: '请输入标题' }]}>
                <Input placeholder="请输入标题" />
              </Form.Item>
            </Col>
            <Col span={12}>
              <Form.Item name="author" label="作者">
                <Input placeholder="请输入作者" />
              </Form.Item>
            </Col>
            <Col span={12}>
              <Form.Item name="source" label="来源">
                <Input placeholder="请输入来源" />
              </Form.Item>
            </Col>
            <Col span={12}>
              <Form.Item name="date" label="日期">
                <DatePicker style={{ width: '100%' }} />
              </Form.Item>
            </Col>
            <Col span={12}>
              <Form.Item name="category" label="分类" rules={[{ required: true, message: '请选择分类' }]}>
                <Select placeholder="请选择分类">
                  {categoryOptions.map(opt => (
                    <Option key={opt.value} value={opt.value}>{opt.label}</Option>
                  ))}
                </Select>
              </Form.Item>
            </Col>
            <Col span={24}>
              <Form.Item name="keywords" label="关键词">
                <Input placeholder="请输入关键词，用逗号分隔" />
              </Form.Item>
            </Col>
            <Col span={12}>
              <Form.Item name="medium" label="传播媒介">
                <Input placeholder="请输入传播媒介" />
              </Form.Item>
            </Col>
            <Col span={12}>
              <Form.Item name="region" label="传播区域">
                <Input placeholder="请输入传播区域" />
              </Form.Item>
            </Col>
            <Col span={24}>
              <Form.Item name="tags" label="标签">
                <Input placeholder="请输入标签，用逗号分隔" />
              </Form.Item>
            </Col>

          </Row>

          <Divider>
            <Space>
              <span>多语种内容</span>
              <Button type="text" icon={<PlusCircleOutlined />} onClick={addContentLanguage}>
                添加语言
              </Button>
            </Space>
          </Divider>

          {formContent.map((content, index) => (
            <Row gutter={16} key={index} style={{ marginBottom: 16 }}>
              <Col span={6}>
                <Select
                  value={content.language}
                  onChange={(value) => {
                    const newContent = [...formContent];
                    newContent[index].language = value;
                    setFormContent(newContent);
                  }}
                  style={{ width: '100%' }}
                >
                  {languageOptions.map(opt => (
                    <Option key={opt.value} value={opt.value}>{opt.label}</Option>
                  ))}
                </Select>
              </Col>
              <Col span={16}>
                <Input.TextArea
                  rows={6}
                  value={content.content}
                  onChange={(e) => {
                    const newContent = [...formContent];
                    newContent[index].content = e.target.value;
                    setFormContent(newContent);
                  }}
                  placeholder={`请输入${languageOptions.find(opt => opt.value === content.language)?.label}内容`}
                  required
                />
              </Col>
              <Col span={2}>
                <Button danger icon={<DeleteOutlined />} onClick={() => removeContentLanguage(index)} disabled={formContent.length === 1} />
              </Col>
            </Row>
          ))}
        </Form>
      </Modal>
    </div>
  );
}

export default CorpusManagement;