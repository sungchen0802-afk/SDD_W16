"""介面層：提供 Gradio 網頁畫面，不包含驗證規則與 Groq 呼叫。"""

import gradio as gr

from config import TONES
from service import format_suggestions, polish_autobiography


def handle_polish(text: str, tone: str) -> tuple[str, str, str]:
    """接收畫面輸入並交由應用邏輯層處理。"""
    result = polish_autobiography(text, tone)
    return result.message, result.rewritten, format_suggestions(result.suggestions)


def create_app() -> gr.Blocks:
    """建立 Gradio 介面。"""
    with gr.Blocks(title="AI 自傳修飾小幫手") as demo:
        gr.Markdown("# AI 自傳修飾小幫手")
        gr.Markdown("使用說明：貼上 50–800 字的自傳或申請動機，選擇語氣後點擊「開始改寫」。")

        text_input = gr.Textbox(
            label="自傳或申請動機原文",
            placeholder="請貼上 50 至 800 字的自傳或申請動機內容...",
            lines=8,
        )
        tone_dropdown = gr.Dropdown(
            choices=TONES,
            value=TONES[0] if TONES else None,
            label="語氣",
        )
        submit_btn = gr.Button("開始改寫", variant="primary")

        status_output = gr.Textbox(label="訊息", interactive=False)
        rewritten_output = gr.Textbox(label="改寫結果", lines=8, interactive=False)
        suggestions_output = gr.Textbox(label="修改建議", lines=5, interactive=False)

        submit_btn.click(
            fn=handle_polish,
            inputs=[text_input, tone_dropdown],
            outputs=[status_output, rewritten_output, suggestions_output],
        )

    return demo


if __name__ == "__main__":
    app = create_app()
    app.launch()
