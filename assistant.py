import os
from typing import List, Dict
from openai import OpenAI

class Assistant:
    def __init__(self, model: str = "gpt-4o-mini"):
        # .env에서 키 가져오기.
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = model
        self.history: List[Dict[str,str]] = [
            {"role": "system", "content": "You are a helpful assistant."}
        ]

    def generate_reply(self, user_input: str) -> str:
        self.history.append({"role": "user", "content": user_input}) # 사용자 입력을 히스토리에 추가
        try:
            response = self.client.responses.create(
                model=self.model,
                input=self.history
        )
            
            # 안전하게 텍스트 추출
            text = ""
            # 1) output_text 속성 확인
            if hasattr(response, "output") and response.output_text:
                text = response.output_text
        
            # 2) output 리스트 확인
            elif hasattr(response, "output") and response.output:
                for item in response.output:
                    if "content" in item:
                        for c in item["content"]:
                            if c.get("type") == "output_text":
                                text += c.get("text", "")
            if not text:
                text = "죄송합니다. 답변을 가져올 수 없습니다."

        except Exception as e:
            text = f"Error: {str(e)}"

        self.history.append({"role": "assistant", "content": text})
        return text
        


        #OpenAi Responses API 호출
        response = self.client.responses.create(
            model=self.model,
            input=self.history
        )

        text = getattr(response, "output_text", str(response)) # 응답에서 텍스트 꺼내기

        self.history.append({"role": "assistant", "content": text}) # 어시스턴트 응답 히스토리에 추가
        return text