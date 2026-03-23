import requests

#the api call to the local server of deepseek
def chat_ai(prompt):
  """Send a single prompt to the local DeepSeek model and return the text reply."""
  url = 'http://localhost:11434/api/chat'
  res = requests.post(url,json={
    "model": "deepseek-r1",
    "messages": [
      {"role": "user", "content": prompt}
    ],
    "stream": False,
    "options": {"temperature": 0.2},
  })
  return res.json().get("message", {}).get("content", "").strip()


#function to get the prompt for the ai to answer the user input or to get the hidden word
def getPrompt(secret_word =None,user_input=None):
  #prompt to get the answer for the guess or question
  if user_input != None:
     return f'''You are a strict game engine.

Hidden word: {secret_word}

Rules:
- You MUST NOT reveal or mention the hidden word.
- You MUST NOT explain anything.
- You MUST NOT describe the process.
- You MUST NOT add extra text.

Task:
- Compare the user's input with the hidden word.

Response Rules:
- If the user's statement/question is true about the hidden word → reply ONLY with "yes"
- If false → reply ONLY with "no"
- If the user directly guesses the word correctly → reply ONLY with "correct"

Input:
{user_input}'''
#prompt to get the hidden word
  else :
    return f"i am playing a game of guess the word , so give me any word and nothing more"

guesses = 20 

secret = 'car'
while(guesses!=0):
  user_input = input(f"what is your guess or question , you got {guesses} guesses left !!")
  Ai = chat_ai(getPrompt(secret,user_input))
  if Ai == "correct":
    print("congratulations you won the game")
    break
  else:    print(Ai)
  guesses -= 1
if guesses == 0:
  print(f"you lost the game the word was {secret}")
