import requests
import json

API_URL = "https://router.huggingface.co/v1/chat/completions"
TOKEN = ""  # ضع Token هنا

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}


messages = []



while True:
    
    user_input = input("toi: ")
    if user_input.lower() == "fin":
        break

    # إضافة رسالة المستخدم لقائمة الرسائل
    messages.append({"role": "user", "content": user_input})

    
    data = {
        "model": "moonshotai/Kimi-K2-Instruct-0905",
        "messages": messages
    }

    
    response = requests.post(API_URL, headers=headers, data=json.dumps(data))
    result = response.json()


    assistant_reply = result["choices"][0]["message"]["content"]


    print("Bot:", assistant_reply)

    print("=================================================")


    messages.append({"role": "assistant", "content": assistant_reply})
