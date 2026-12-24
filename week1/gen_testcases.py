import os
import requests

def load_env(param = ''):
    base_path = os.path.dirname(os.path.abspath(__file__))
    env_path = os.path.join(base_path, '.env')
    conf = {}
    with open(env_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            conf[line.split('=')[0]] = line.split('=')[1]
    try:
        return conf[param]
    except KeyError as e :
        raise KeyError(messages = f"参数不存在: {param}，请检查.env")


def call_LLM(message):
    api_key = load_env('LLM_API_KEY')
    model = load_env('LLM_MODEL')
    base_url = load_env('LLM_BASE_URL')

    headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": 'application/json'
    }
    payload = {
            "model": model,
            "messages": message,
            "temperature": 0.2

    }

    response  = requests.post(base_url, json = payload, headers = headers)
    return response.json()

def handle_content_save(content):
    pass


messages = [
    {"role": "system", "content": "你是一个只输出合法JSON的测试助手，不要输出任何解释或markdown代码块。"},
    {"role": "user", "content": "根据“用户登录接口：用户名和密码必填，密码错误5次锁定”生成3条测试用例。只返回JSON数组，每个元素包含 case_id, title, type, steps, expected。"}
]

content = call_LLM(messages)['choices'][0]['message']['content']
print(type(content))
