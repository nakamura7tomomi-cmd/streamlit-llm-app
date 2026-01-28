import os
import streamlit as st
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

# 環境変数をロード
load_dotenv()

# Streamlitのページ設定
st.set_page_config(page_title="LLM専門家アドバイス", page_icon="🤖")

# タイトルと説明
st.title("🤖 LLM専門家アドバイスWebアプリ")
st.write(
    """
このアプリは、入力したテキストをLLMに渡して回答を表示します。  
ラジオボタンで「専門家タイプ」を選ぶと、LLMの振る舞い（視点・口調）が変わります。

**使い方**
1. 専門家タイプを選択  
2. 質問を入力  
3. 「送信」を押す  
"""
)

# 専門家タイプの選択
expert_choice = st.radio(
    "専門家タイプを選んでください",
    ["A: 心理カウンセラー", "B: フィットネストレーナー"],
    horizontal=True
)

# ユーザー入力
user_text = st.text_input("質問を入力してください（例：ストレス解消法を教えて / 効率的な筋トレ方法は？）")

# LLMからの回答を取得する関数
def get_llm_answer(input_text: str, selected_expert: str) -> str:
    if selected_expert.startswith("A"):
        system_prompt = (
            "あなたは優秀な心理カウンセラーです。相手の悩みを丁寧に聞き、心が軽くなるようなアドバイスをしてください。"
            "優しく共感的な口調で答えてください。"
        )
    else:
        system_prompt = (
            "あなたはプロのフィットネストレーナーです。初心者でも取り組みやすい運動や健康的な生活習慣を提案してください。"
            "安全で効果的なアドバイスを心がけてください。"
        )

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7,
    )

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=input_text),
    ]

    result = llm.invoke(messages)
    return result.content

# ボタンが押されたときの処理
if st.button("送信"):
    if not user_text.strip():
        st.warning("質問を入力してください。")
    elif not os.getenv("OPENAI_API_KEY"):
        st.error("OPENAI_API_KEY が見つかりません。.env（ローカル）または Secrets（デプロイ）を確認してください。")
    else:
        with st.spinner("回答を生成中..."):
            answer = get_llm_answer(user_text, expert_choice)
        st.subheader("回答")
        st.write(answer)