from langchain_ollama import ChatOllama
from langchain_classic.agents import (
    AgentExecutor,
    create_tool_calling_agent
)

from prompt_template import PROMPT
from tools import TOOLS



MODEL_NAME = "qwen2.5:3b"


llm = ChatOllama(
    model=MODEL_NAME,
    temperature=0
)

agent = create_tool_calling_agent(
    llm=llm,
    tools=TOOLS,
    prompt=PROMPT
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=TOOLS,
    verbose=True
)


print("=" * 60)
print("COLLEGE ASSISTANT")
print("=" * 60)

print(f"Model Loaded: {MODEL_NAME}")

print("\nFeatures:")
print("- Attendance Calculator")
print("- Result Calculator")
print("- Fee Balance Calculator")
print("- Library Fine Calculator")
print("- Hostel Fee Calculator")
print("- Student Information Tool")

print("\nExamples:")
print("- Calculate attendance for 120 total classes and 95 attended")
print("- Calculate result for marks 80, 75, 90, 85, 88")
print("- Show fee balance for total fee 50000 and paid 35000")
print("- Calculate library fine for 6 delayed days")
print("- Calculate hostel fee for monthly fee 5000 and 8 months")
print("- Show student information for student id 101")

print("\nType 'exit' to quit\n")



while True:

    user_input = input("Student: ").strip()

    if user_input.lower() == "exit":

        print("\nAssistant: Goodbye!")

        break

    if not user_input:
        continue

    response = agent_executor.invoke(
        {"input": user_input}
    )

    assistant_message = response["output"]

    print(
        f"\nAssistant: {assistant_message}\n"
    )
