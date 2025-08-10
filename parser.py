#now using ollama we will download ai chatbots and that will parse what we want to parse in out data 
from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate

template = (
    "You are tasked with extracting specific information from the following text content: {chunks}. "
    "Please follow these instructions carefully: \n\n"
    "1. **Extract Information:** Only extract the information that directly matches the provided description: {parse_description}. "
    "2. **No Extra Content:** Do not include any additional text, comments, or explanations in your response. "
    "3. **Empty Response:** If no information matches the description, return an empty string ('')."
    "4. **Direct Data Only:** Your output should contain only the data that is explicitly requested, with no other text."
)

model = Ollama(model='gemma3:1b')

def parsing_with_ollama(dom_chunks,parse_description):
    prompt = ChatPromptTemplate.from_template(template)
    chain = prompt | model

    parsed_result = []

    for i, chunk in enumerate(dom_chunks,start=1):
        response = chain.invoke({'chunks':chunk ,'parse_description':parse_description})
        print(f'parsed bathc {i} of {len(dom_chunks)}')
        parsed_result.append(response)
    
    return "\n".join(parsed_result)    # join all parsed result with \n