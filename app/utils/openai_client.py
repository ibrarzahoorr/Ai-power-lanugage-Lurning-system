from openai import OpenAI
import json
from ..config import get_settings

settings = get_settings()
client = OpenAI(api_key=settings.OPENAI_API_KEY)

def get_ai_tutor_response(user_message: str, chat_history: list):
    messages = [
        {"role": "system", "content": "You are a helpful AI English Language Tutor. Correct user's grammar if necessary, provide suggestions for improvement, and continue the conversation naturally. Format your response clearly."}
    ]
    for msg in chat_history:
        messages.append({"role": "user", "content": msg.user_message})
        messages.append({"role": "assistant", "content": msg.ai_response})
    
    messages.append({"role": "user", "content": user_message})

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messages
    )
    return response.choices[0].message.content

def assess_user_level(test_answers: list):
    prompt = f"Assess the user's English level based on these answers: {test_answers}. Options: Beginner, Intermediate, Advanced. Return ONLY the level name."
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}]
    )
    level = response.choices[0].message.content.strip()
    return level

def generate_dynamic_quiz(difficulty: str):
    prompt = f"Generate 5 multiple choice questions for a '{difficulty}' level English learner. Format response as JSON object with a key 'quizzes' containing a list: [{{'question': '...', 'options': ['...'], 'correct_answer': '...'}}]"
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"}
    )
    return json.loads(response.choices[0].message.content)

def evaluate_pronunciation_text(transcription: str, original_word: str = "some text"):
    prompt = f"The user intended to say something like '{original_word}' but transcribed as '{transcription}'. Evaluate if there are any clear pronunciation-related errors and provide a score 0-100 and feedback."
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
