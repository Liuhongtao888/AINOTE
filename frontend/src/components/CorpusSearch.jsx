import React, { useState, useEffect } from 'react';
import { Form, Input, Select, DatePicker, Button, Card, Typography, Row, Col, Space, Divider, Tabs, message } from 'antd';
import { SearchOutlined, ReloadOutlined } from '@ant-design/icons';
import api from '../utils/api';

const { Title, Text, Paragraph } = Typography;
const { Option } = Select;
const { RangePicker } = DatePicker;
const { TabPane } = Tabs;

function CorpusSearch() {
  const [form] = Form.useForm();
  const [corpora, setCorpora] = useState([]);
  const [loading, setLoading] = useState(false);
  const [pagination, setPagination] = useState({ current: 1, pageSize: 10 });
  const [searchRecords, setSearchRecords] = useState([]);
  const [activeTab, setActiveTab] = useState('search');

  // 从localStorage加载查询记录
  useEffect(() => {
    const records = localStorage.getItem('corpusSearchRecords');
    if (records) {
      try {
        setSearchRecords(JSON.parse(records));
      } catch (error) {
        console.error('解析查询记录失败:', error);
      }
    }
  }, []);

  // 保存查询记录到localStorage
  const saveSearchRecord = (params) => {
    const newRecord = {
      id: Date.now(),
      timestamp: new Date().toISOString(),
      params: {
        ...params,
        date_from: params.date_from ? new Date(params.date_from).toLocaleString() : undefined,
        date_to: params.date_to ? new Date(params.date_to).toLocaleString() : undefined,
        search_mode: params.search_mode === 'fuzzy' ? '模糊查询' : '精准查询'
      }
    };
    
    const updatedRecords = [newRecord, ...searchRecords.slice(0, 9)]; // 最多保存10条记录
    setSearchRecords(updatedRecords);
    localStorage.setItem('corpusSearchRecords', JSON.stringify(updatedRecords));
  };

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

  // 查询语料
  const handleSearch = async (values, saveRecord = true) => {
    try {
      // 检查是否至少有一个查询条件（除了查询模式）
      const hasSearchCondition = Object.keys(values).some(key => 
        key !== 'search_mode' && 
        values[key] !== undefined && 
        values[key] !== '' && 
        (typeof values[key] !== 'object' || values[key].length > 0)
      );
      
      if (!hasSearchCondition) {
        message.error('查询失败：请至少填写一个查询条件');
        setLoading(false);
        return;
      }
      
      setLoading(true);
      const params = {
        title: values.title,
        author: values.author,
        source: values.source,
        category: values.category,
        keywords: values.keywords,
        language: values.language,
        medium: values.medium,
        region: values.region,
        date_from: values.date_range?.[0]?.toISOString(),
        date_to: values.date_range?.[1]?.toISOString(),
        tag: values.tag,
        search_mode: values.search_mode,
        skip: (pagination.current - 1) * pagination.pageSize,
        limit: pagination.pageSize
      };

      // 移除undefined值
      Object.keys(params).forEach(key => params[key] === undefined && delete params[key]);

      const response = await api.get('/corpus/search/advanced', { params });
      setCorpora(response.data);
      message.success('查询成功');
      
      // 保存查询记录
      if (saveRecord) {
        saveSearchRecord(params);
      }
    } catch (error) {
      console.error('查询失败:', error);
      message.error('查询失败，请稍后重试');
    } finally {
      setLoading(false);
    }
  };

  // 重新执行历史查询
  const reExecuteSearch = (record) => {
    // 转换日期格式
    const dateRange = [];
    if (record.params.date_from) {
      dateRange[0] = new Date(record.params.date_from);
    }
    if (record.params.date_to) {
      dateRange[1] = new Date(record.params.date_to);
    }

    // 转换查询模式
    const searchMode = record.params.search_mode === '模糊查询' ? 'fuzzy' : 'exact';

    // 填充表单
    form.setFieldsValue({
      search_mode: searchMode,
      title: record.params.title,
      author: record.params.author,
      source: record.params.source,
      category: record.params.category,
      keywords: record.params.keywords,
      language: record.params.language,
      medium: record.params.medium,
      region: record.params.region,
      date_range: dateRange.length > 0 ? dateRange : undefined,
      tag: record.params.tag
    });

    // 执行查询
    handleSearch(form.getFieldsValue(), false);
    
    // 切换到查询标签页
    setActiveTab('search');
  };

  // 删除查询记录
  const deleteSearchRecord = (id) => {
    const updatedRecords = searchRecords.filter(record => record.id !== id);
    setSearchRecords(updatedRecords);
    localStorage.setItem('corpusSearchRecords', JSON.stringify(updatedRecords));
  };

  // 重置表单
  const handleReset = () => {
    form.resetFields();
    setCorpora([]);
  };

  // 语料卡片渲染
  const renderCorpusCard = (corpus) => {
    const contentTabs = corpus.contents.map(content => (
      <TabPane tab={languageOptions.find(opt => opt.value === content.language)?.label || content.language} key={content.language}>
        <Paragraph ellipsis={{ rows: 10, expandable: true, symbol: '展开' }}>
          {content.content}
        </Paragraph>
      </TabPane>
    ));

    return (
      <Card 
        key={corpus.id} 
        size="small"
        className="corpus-card"
      >
        <Tabs defaultActiveKey={corpus.contents[0]?.language}>
          {contentTabs}
        </Tabs>
      </Card>
    );
  };

  return (
    <div className="corpus-search">
      <Title level={2} style={{ marginBottom: 24 }}>
        <SearchOutlined /> 语料查询
      </Title>

      <Tabs activeKey={activeTab} onChange={setActiveTab}>
        <TabPane tab="查询" key="search">
          <Card title="查询条件" size="small" className="search-form-card">
            <Form
              form={form}
              layout="vertical"
              onFinish={handleSearch}
              initialValues={{ search_mode: 'fuzzy' }}
            >
              <Row gutter={[16, 16]}>
                <Col xs={24} sm={12} md={8} lg={6}>
                  <Form.Item name="search_mode" label="查询模式">
                    <Select placeholder="选择查询模式" defaultValue="fuzzy">
                      <Option value="fuzzy">模糊查询</Option>
                      <Option value="exact">精准查询</Option>
                    </Select>
                  </Form.Item>
                </Col>
                <Col xs={24} sm={12} md={8} lg={6}>
                  <Form.Item name="title" label="标题">
                    <Input placeholder="输入标题关键词" />
                  </Form.Item>
                </Col>
                <Col xs={24} sm={12} md={8} lg={6}>
                  <Form.Item name="author" label="作者">
                    <Input placeholder="输入作者姓名" />
                  </Form.Item>
                </Col>
                <Col xs={24} sm={12} md={8} lg={6}>
                  <Form.Item name="source" label="来源">
                    <Input placeholder="输入来源名称" />
                  </Form.Item>
                </Col>
                <Col xs={24} sm={12} md={8} lg={6}>
                  <Form.Item name="category" label="分类">
                    <Select placeholder="选择分类">
                      {categoryOptions.map(opt => (
                        <Option key={opt.value} value={opt.value}>{opt.label}</Option>
                      ))}
                    </Select>
                  </Form.Item>
                </Col>
                <Col xs={24} sm={12} md={8} lg={6}>
                  <Form.Item name="language" label="语言">
                    <Select placeholder="选择语言">
                      {languageOptions.map(opt => (
                        <Option key={opt.value} value={opt.value}>{opt.label}</Option>
                      ))}
                    </Select>
                  </Form.Item>
                </Col>
                <Col xs={24} sm={12} md={8} lg={6}>
                  <Form.Item name="keywords" label="关键词">
                    <Input placeholder="输入关键词" />
                  </Form.Item>
                </Col>
                <Col xs={24} sm={12} md={8} lg={6}>
                  <Form.Item name="medium" label="传播媒介">
                    <Input placeholder="输入传播媒介" />
                  </Form.Item>
                </Col>
                <Col xs={24} sm={12} md={8} lg={6}>
                  <Form.Item name="region" label="传播区域">
                    <Input placeholder="输入传播区域" />
                  </Form.Item>
                </Col>
                <Col xs={24} sm={24} md={16} lg={12}>
                  <Form.Item name="date_range" label="时间范围">
                    <RangePicker style={{ width: '100%' }} />
                  </Form.Item>
                </Col>
                <Col xs={24} sm={12} md={8} lg={6}>
                  <Form.Item name="tag" label="标签">
                    <Input placeholder="输入标签" />
                  </Form.Item>
                </Col>
              </Row>

              <Space style={{ width: '100%', justifyContent: 'center', marginTop: 24 }}>
                <Button type="primary" htmlType="submit" icon={<SearchOutlined />} loading={loading}>
                  查询
                </Button>
                <Button icon={<ReloadOutlined />} onClick={handleReset}>
                  重置
                </Button>
              </Space>
            </Form>
          </Card>

          <Divider />

          {corpora.length > 0 ? (
            <div className="corpus-results">
              <Row gutter={[16, 16]}>
                {corpora.map(corpus => (
                  <Col xs={24} key={corpus.id}>
                    {renderCorpusCard(corpus)}
                  </Col>
                ))}
              </Row>
            </div>
          ) : (
            loading ? null : (
              <Card bordered={false} className="no-results">
                <Row justify="center" align="middle" style={{ height: 200 }}>
                  <Col>
                    <Text type="secondary">暂无查询结果，请尝试调整查询条件</Text>
                  </Col>
                </Row>
              </Card>
            )
          )}
        </TabPane>
        
        <TabPane tab="查询记录" key="records">
          <Card title="历史查询记录" size="small">
            {searchRecords.length > 0 ? (
              <div className="search-records">
                {searchRecords.map(record => (
                  <Card
                    key={record.id}
                    size="small"
                    style={{ marginBottom: 12 }}
                    extra={
                      <Button 
                        type="text" 
                        danger 
                        onClick={() => deleteSearchRecord(record.id)}
                      >
                        删除
                      </Button>
                    }
                  >
                    <Row gutter={16}>
                      <Col span={24}>
                        <Text strong>查询时间：</Text>
                        <Text>{new Date(record.timestamp).toLocaleString()}</Text>
                      </Col>
                      {Object.entries(record.params).map(([key, value]) => {
                        if (!value || value === '') return null;
                        
                        const labelMap = {
                          search_mode: '查询模式',
                          title: '标题',
                          author: '作者',
                          source: '来源',
                          category: '分类',
                          keywords: '关键词',
                          language: '语言',
                          medium: '传播媒介',
                          region: '传播区域',
                          date_from: '起始日期',
                          date_to: '结束日期',
                          tag: '标签'
                        };
                        
                        return (
                          <Col xs={24} sm={12} md={8} lg={6} key={key}>
                            <Text strong>{labelMap[key] || key}：</Text>
                            <Text>{value}</Text>
                          </Col>
                        );
                      })}
                      <Col span={24} style={{ marginTop: 12, textAlign: 'right' }}>
                        <Button 
                          type="primary" 
                          size="small" 
                          onClick={() => reExecuteSearch(record)}
                        >
                          重新查询
                        </Button>
                      </Col>
                    </Row>
                  </Card>
                ))}
              </div>
            ) : (
              <Row justify="center" align="middle" style={{ height: 200 }}>
                <Col>
                  <Text type="secondary">暂无查询记录</Text>
                </Col>
              </Row>
            )}
          </Card>
        </TabPane>
      </Tabs>
    </div>
  );
}

export default CorpusSearch;