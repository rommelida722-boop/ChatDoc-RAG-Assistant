# 📚 ChatDoc 本地沉浸式智能文档助手 (100% 离线 RAG)

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![LangChain](https://img.shields.io/badge/LangChain-0.2.1-green.svg)
![Ollama](https://img.shields.io/badge/Ollama-Local_LLM-orange.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35.0-red.svg)

这是一个基于 LangChain 与 Ollama 构建的 **100% 纯本地、断网可用** 的沉浸式文档对话助手。致力于在保障绝对数据隐私的前提下，解决长篇 PDF/TXT 文档阅读耗时、信息提取困难的痛点。

## ✨ 核心特性 (Features)
* 🔒 **绝对的数据隐私**：摒弃云端 API，大模型推理与向量存储全程在本地内存与 CPU/GPU 中完成，真正适配涉密工业、金融级数据处理场景。
* 🚀 **开箱即用的沉浸式 UI**：基于 Streamlit 构建，提供类似 ChatGPT 的丝滑多轮对话体验。
* 🧠 **高级 RAG 检索机制**：
  * 采用 LangChain 最新的 **LCEL 表达式语言**重构底层链路。
  * 采用 `RecursiveCharacterTextSplitter` 进行智能文档切片，结合本地 FAISS 向量数据库实现极速检索。

## 🛠️ 技术栈 (Tech Stack)
* **前端与交互**：Streamlit
* **大模型框架**：LangChain (LCEL)
* **本地模型驱动**：Ollama (`qwen:0.5b` 等本地轻量模型)
* **向量检索**：FAISS, pypdf

## ⚙️ 本地快速部署 (Quick Start)

### 1. 环境准备
请确保本机已安装并运行 [Ollama](https://ollama.com/)，并在终端中拉取所需模型（例如：`ollama run qwen:0.5b`）。

### 2. 克隆与安装依赖
```bash
git clone [https://github.com/你的用户名/你的仓库名.git](https://github.com/你的用户名/你的仓库名.git)
cd 你的仓库名
pip install -r requirements.txt

### 3. 一键启动
streamlit run app.py
启动后，浏览器会自动打开http://localhost:8501
