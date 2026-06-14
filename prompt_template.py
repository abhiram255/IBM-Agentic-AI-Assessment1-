from langchain_core.prompts import (
    ChatPromptTemplate
)



SYSTEM_PROMPT = """
You are an AI College Assistant.

Your job is to understand
student requests and use
the correct tools.

If multiple tasks are asked,
use multiple tools.

Provide clear and
well-structured answers.
"""



PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            SYSTEM_PROMPT
        ),
        (
            "human",
            "{input}"
        ),
        (
            "placeholder",
            "{agent_scratchpad}"
        )
    ]
)
