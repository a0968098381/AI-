"""Gradio 網頁介面。"""

import gradio as gr

from ai_client import rewrite_with_ai
from config import TONES
from logic import rewrite_text


def run_rewrite(original_text, tone):
    message, rewritten, suggestions = rewrite_text(
        original_text, tone, rewrite_with_ai
    )
    suggestion_text = "\n".join(
        f"{index}. {suggestion}"
        for index, suggestion in enumerate(suggestions, start=1)
    )
    return message, rewritten, suggestion_text


with gr.Blocks(title="AI 自傳修飾小幫手") as demo:
    gr.Markdown("# AI 自傳修飾小幫手")
    gr.Markdown("請貼上 50～800 字的自傳或申請動機，選擇語氣後按下「開始改寫」。")
    gr.Markdown("""
    ### 使用步驟
    1. 輸入 50～800 字的自傳或申請動機。
    2. 選擇正式或親切的語氣。
    3. 按下「開始改寫」。
    4. 查看 AI 改寫結果及修改建議。
    """)

    original_input = gr.Textbox(
        label="自傳原文",
        placeholder="請在這裡貼上自傳或申請動機（50～800 字）",
        lines=10,
    )
    tone_input = gr.Dropdown(
        choices=TONES,
        value=TONES[0],
        label="希望使用的語氣",
    )
    submit_button = gr.Button("開始改寫", variant="primary")

    status_output = gr.Textbox(label="處理結果", interactive=False)
    rewritten_output = gr.Textbox(label="AI 改寫結果", lines=10, interactive=False)
    suggestions_output = gr.Textbox(label="修改建議（最多 3 條）", lines=4, interactive=False)

    submit_button.click(
        fn=run_rewrite,
        inputs=[original_input, tone_input],
        outputs=[status_output, rewritten_output, suggestions_output],
    )

if __name__ == "__main__":
    demo.launch()
