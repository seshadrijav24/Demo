import gradio as gr
from transformers import pipeline

# Load a lightweight model
chatbot = pipeline(
    "text2text-generation",
    model="google/flan-t5-base"
)

SYSTEM_PROMPT = """
You are an AI Disaster Assistant.

Provide short, accurate emergency guidance for:
- Earthquakes
- Floods
- Fires
- Cyclones
- Landslides
- Tsunamis

Keep responses practical and safety-focused.
"""

def disaster_assistant(user_input):
    prompt = SYSTEM_PROMPT + "\nUser: " + user_input + "\nAssistant:"
    result = chatbot(prompt, max_new_tokens=100)
    return result[0]["generated_text"]

demo = gr.Interface(
    fn=disaster_assistant,
    inputs=gr.Textbox(
        lines=4,
        placeholder="Example: There is an earthquake. What should I do?"
    ),
    outputs="text",
    title="🌍 Disaster Voice Assistant",
    description="Ask questions about disaster preparedness and emergency response."
)

demo.launch()
