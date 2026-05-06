# 智扫通机器人智能客服系统

## 项目简介

智扫通机器人智能客服系统是一个基于RAG（检索增强生成）和ReAct（推理-行动）范式的智能客服系统，专门为扫地机器人和扫拖一体机器人提供专业咨询服务。该系统结合了向量数据库、大语言模型和智能Agent技术，能够根据用户提问自动检索知识库、调用外部工具（如天气查询、用户定位等），并提供专业、准确的回答。

## 核心功能

1. **智能问答**：基于向量数据库的RAG技术，从扫地机器人知识库中检索相关信息并生成专业回答
2. **天气查询**：通过高德地图API获取指定城市的实时天气信息，判断环境是否适合机器人使用
3. **用户定位**：自动识别用户所在城市，提供本地化服务
4. **使用报告生成**：根据用户使用记录生成个性化的机器人使用情况报告
5. **多工具协同**：通过ReAct机制，智能体能够自主判断何时调用哪个工具，并按顺序执行多个工具调用

## 技术架构

### 核心组件

1. **ReactAgent** (`agent/react_agent.py`)
   - 基于LangChain的智能体实现
   - 支持流式输出
   - 集成多个工具和中间件

2. **工具集** (`agent/tools/agent_tools.py`)
   - `rag_summarize`: 从向量库检索并总结信息
   - `get_weather`: 查询指定城市天气
   - `get_user_location`: 获取用户所在城市
   - `get_user_id`: 获取用户ID
   - `get_current_month`: 获取当前月份
   - `fetch_external_data`: 获取用户使用记录
   - `fill_context_for_report`: 为报告生成注入上下文

3. **中间件** (`agent/tools/middleware.py`)
   - `monitor_tool`: 监控工具调用
   - `log_before_model`: 在模型调用前记录日志
   - `report_prompt_switch`: 动态切换提示词

4. **RAG服务** (`rag/rag_service.py`)
   - 向量检索与总结服务
   - 支持从Chroma向量库检索相关文档

5. **向量存储** (`rag/vector_store.py`)
   - 基于Chroma的向量数据库
   - 支持PDF和TXT文档加载
   - 自动文档分割和向量化
   - MD5去重机制

6. **模型工厂** (`model/factory.py`)
   - 提供聊天模型和嵌入模型
   - 支持阿里云通义千问系列模型

### 配置文件

- `config/agent.yml`: Agent相关配置（外部数据路径、高德地图API配置）
- `config/chroma.yml`: 向量数据库配置（集合名称、存储路径、分块参数等）
- `config/prompts.yml`: 提示词路径配置
- `config/rag.yml`: RAG模型配置（聊天模型和嵌入模型名称）

### 提示词系统

- `prompts/main_prompt.txt`: 主系统提示词，定义智能体的核心行为准则
- `prompts/rag_summarize.txt`: RAG总结提示词，用于基于参考资料生成回答
- `prompts/report_prompt.txt`: 报告生成提示词，用于生成用户使用报告

## 项目结构

```
P5_Agent项目案例/
├── agent/                  # Agent相关代码
│   ├── react_agent.py      # ReactAgent实现
│   └── tools/              # 工具和中间件
│       ├── agent_tools.py  # 工具函数
│       └── middleware.py   # 中间件
├── app.py                  # Streamlit Web应用入口
├── chroma_db/              # Chroma向量数据库存储目录
├── config/                 # 配置文件目录
│   ├── agent.yml
│   ├── chroma.yml
│   ├── prompts.yml
│   └── rag.yml
├── data/                   # 数据目录
│   ├── external/           # 外部数据（用户使用记录）
│   └── *.txt/*.pdf         # 知识库文档
├── md5.text                # 文件MD5记录，用于去重
├── model/                  # 模型工厂
│   ├── __init__.py
│   └── factory.py
├── prompts/                # 提示词目录
│   ├── main_prompt.txt
│   ├── rag_summarize.txt
│   └── report_prompt.txt
├── rag/                    # RAG服务
│   ├── rag_service.py
│   └── vector_store.py
└── utils/                  # 工具函数
    ├── __init__.py
    ├── config_handler.py   # 配置处理
    ├── file_handler.py     # 文件处理
    ├── logger_handler.py   # 日志处理
    ├── path_tool.py        # 路径工具
    └── prompt_loader.py    # 提示词加载
```

## 安装与运行

### 环境要求

- Python 3.8+
- 依赖包见`requirements.txt`（需创建）

### 安装步骤

1. 克隆项目到本地
2. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

3. 配置高德地图API密钥：
   - 编辑`config/agent.yml`文件
   - 将`gaodekey`字段替换为你的高德地图API密钥

4. 准备知识库数据：
   - 将PDF或TXT格式的知识库文档放入`data`目录
   - 系统会自动加载并建立向量索引

### 运行应用

启动Streamlit Web应用：

```bash
streamlit run app.py
```

## 使用说明

### 智能问答

用户可以提出关于扫地机器人的任何问题，系统会自动检索知识库并生成专业回答。

示例问题：
- "小户型适合哪些扫地机器人？"
- "扫地机器人迷路了怎么办？"
- "如何保养扫地机器人？"

### 天气查询

系统可以根据用户所在城市或指定城市查询天气信息，并判断是否适合使用扫地机器人。

示例：
- "今天天气怎么样？"
- "上海现在适合用扫地机器人吗？"

### 使用报告生成

系统可以根据用户的使用记录生成个性化报告。

示例：
- "生成我的使用报告"
- "查看我的6月使用记录"

## 技术特点

1. **ReAct推理机制**：智能体能够自主思考、行动、观察和再思考，实现复杂问题的逐步解决
2. **动态提示词切换**：根据场景自动切换提示词，优化不同任务的表现
3. **向量检索增强**：结合向量数据库和大语言模型，提供准确、专业的回答
4. **多工具协同**：智能体能够自主判断何时调用哪个工具，并按顺序执行多个工具调用
5. **流式输出**：支持实时流式输出，提升用户体验
6. **日志监控**：完善的日志系统，便于调试和监控

## 扩展性

系统采用模块化设计，易于扩展：

1. 添加新工具：在`agent/tools/agent_tools.py`中添加新的工具函数
2. 添加新提示词：在`prompts`目录下添加新的提示词文件，并在`config/prompts.yml`中配置
3. 集成新模型：在`model/factory.py`中添加新的模型工厂
4. 扩展知识库：将新的PDF或TXT文档放入`data`目录，系统会自动加载

## 注意事项

1. 首次运行时，系统会自动加载知识库文档并建立向量索引，可能需要一些时间
2. 高德地图API密钥需要自行申请并配置，否则天气查询功能无法使用
3. 系统使用阿里云通义千问系列模型，需要配置相应的API密钥
4. 日志文件保存在`logs`目录下，便于调试和问题排查

## 许可证

本项目仅供学习和研究使用。

## 联系方式

如有问题或建议，欢迎提出Issue或Pull Request。
