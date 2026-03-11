from flask import Flask, request, jsonify
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os

app = Flask(__name__)
os.environ["OPENAI_API_KEY"] = "your-api-key-here"

# LangChain Setup
template = "Write a YouTube script about {topic} for a {audience} audience."
prompt = ChatPromptTemplate.from_template(template)
model = ChatOpenAI(model="gpt-4o")
chain = prompt | model | StrOutputParser()

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    # Run the LangChain logic
    result = chain.invoke({"topic": data['topic'], "audience": data['audience']})
    return jsonify({"script": result})

if __name__ == '__main__':
    app.run(port=5000)