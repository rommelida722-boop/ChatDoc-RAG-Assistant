# 📚 ChatDoc 智能文档助手 (RAG)

这是一个基于大语言模型构建的沉浸式文档对话助手。用户可以上传长篇 PDF 或 TXT 文档，系统会自动解析、切片并构建向量知识库，从而实现针对文档内容的精准问答。

## 🌟 核心亮点
* **开箱即用**：基于 Streamlit 构建了极其流畅的前端对话 UI。
* **双架构支持**：兼容本地 Ollama 部署（保护绝对隐私）与云端阿里云通义千问 API 部署（极简 To-C 体验）。
* **高级检索机制**：采用了 LangChain 最新的 LCEL 链式语法，内置历史记录感知（History-Aware）检索器，支持复杂的上下文多轮对话。

## 🛠️ 技术栈
* **前端与交互**：Streamlit
* **大模型框架**：LangChain (LCEL)
* **向量数据库**：FAISS
* **大模型引擎**：阿里云 DashScope (qwen-turbo / text-embedding-v1)

## 🚀 本地快速启动
1. 克隆本项目并安装依赖：
   ```bash
   pip install -r requirements.txt
