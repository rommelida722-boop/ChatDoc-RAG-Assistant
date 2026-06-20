import streamlit as st
import os
import tempfile
import warnings
import requests
import json
warnings.filterwarnings("ignore")

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OllamaEmbeddings

OLLAMA_HOST = "http://127.0.0.1:11434"

def ollama_chat(model, messages):
    """直接用 requests 调用 Ollama HTTP API"""
    r = requests.post(
        f"{OLLAMA_HOST}/api/chat",
        json={"model": model, "messages": messages, "stream": False},
        timeout=120
    )
    r.raise_for_status()
    return r.json()["message"]["content"]

# ==========================================
# 1. 页面基本设置与 UI 布局
# ==========================================
st.set_page_config(page_title="ChatDoc 智能文档助手", page_icon="📚", layout="wide")
st.title("📚 本地沉浸式 ChatDoc 助手")
st.markdown("基于 Ollama + LangChain 构建的纯本地 RAG 应用")

# ==========================================
# 2. 状态管理
# ==========================================
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "ollama_history" not in st.session_state:
    st.session_state.ollama_history = []
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

# ==========================================
# 3. 侧边栏：文档上传
# ==========================================
with st.sidebar:
    st.header("📄 文档知识库")
    uploaded_file = st.file_uploader("上传 PDF 或 TXT 文档", type=["pdf", "txt"])

    if uploaded_file and not st.session_state.vector_store:
        with st.spinner("正在解析文档并构建本地大脑..."):
            suffix = "." + uploaded_file.name.split(".")[-1]
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp_file:
                tmp_file.write(uploaded_file.getvalue())
                tmp_file_path = tmp_file.name

            if uploaded_file.name.endswith(".pdf"):
                loader = PyPDFLoader(tmp_file_path)
            else:
                loader = TextLoader(tmp_file_path, encoding="utf-8")
            docs = loader.load()

            splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
            chunks = splitter.split_documents(docs)

            embeddings = OllamaEmbeddings(model="nomic-embed-text", base_url=OLLAMA_HOST)
            st.session_state.vector_store = FAISS.from_documents(chunks, embeddings)

            st.success("✅ 知识库构建完成！现在可以开始提问了。")
            os.remove(tmp_file_path)

# ==========================================
# 4. 主界面：多轮对话
# ==========================================
for msg in st.session_state.chat_history:
    st.chat_message(msg["role"]).write(msg["content"])

user_query = st.chat_input("请向文档提问 (例如：文档的核心观点是什么？)")

if user_query:
    st.session_state.chat_history.append({"role": "user", "content": user_query})
    st.chat_message("user").write(user_query)

    if not st.session_state.vector_store:
        st.error("请先在左侧上传文档！")
    else:
        with st.chat_message("assistant"):
            with st.spinner("AI 正在翻阅文档并思考..."):
                retriever = st.session_state.vector_store.as_retriever(search_kwargs={"k": 3})
                related_docs = retriever.invoke(user_query)
                context = "\n\n".join([d.page_content for d in related_docs])

                system_msg = {
                    "role": "system",
                    "content": f"你是一个文档助手，请根据以下文档内容用中文回答问题：\n\n{context}"
                }
                user_msg = {"role": "user", "content": user_query}
                messages = [system_msg] + st.session_state.ollama_history + [user_msg]

                answer = ollama_chat("qwen2:0.5b", messages)

                st.session_state.ollama_history.append(user_msg)
                st.session_state.ollama_history.append({"role": "assistant", "content": answer})

                st.write(answer)
                st.session_state.chat_history.append({"role": "assistant", "content": answer})