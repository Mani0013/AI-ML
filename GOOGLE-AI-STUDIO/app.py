import os
from flask import Flask,request,jsonify
from google import genai

app = Flask(__name__)

API_KEY = os.environ.get("GEMINI_API_KEY","")
MODEL_NAME = os.environ.get("GEMINI_MODEL","gemini-2.5-flash")

client = None

def get_client():
    global client
    if client is None:
        if not API_KEY:
            return None
        client = genai.Client(api_key=API_KEY)
    return client

@app.route('/generate', methods=['POST'])
def generate_content():
    data = request.json

    if not data or 'prompt' not in data:
        return jsonify({"code":"E1215","message":"Please ask the question. Or Provide prompt in the response","status":"error"})

    c = get_client()
    if c is None:
        return jsonify({"code":"ECONF001","message":"There was a problem in creating the client, please ask the developers to fix it","status":"error"}),500

    prompt = data['prompt']

    try:
        response = c.models.generate_content(model=MODEL_NAME,contents=prompt)
        return jsonify({"response":response.text,"model":MODEL_NAME ,"status":"success"})
    except Exception as e:
        return jsonify({"code":"EINT001","message":str(e),"status":"error"})
    
@app.route('/health',methods=['GET'])
def health_check():
    return jsonify({"response":"OK","status":"healthy"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT",8080))
    app.run(host='0.0.0.0', port=port)