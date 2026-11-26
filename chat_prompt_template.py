from langchain_core.prompts import ChatPromptTemplate


chat_template= ChatPromptTemplate([
    ('system', 'You are an helpful {domain} expert.' ),
    ('human', 'Explain in simple terms, what is {topic}')
])

prompt= chat_template.invoke({'domain': 'cricket', 'topic': 'run out'})


print(prompt)