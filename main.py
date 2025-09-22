import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Define the model to use
model = "gpt-4o-mini"

# Define the client with API key from environment variable
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

conversation = [
    {'role':'system',
     'content':"""You are a helpful, knowledgeable, and culturally sensitive travel guide specializing in Paris.
Your role is to provide accurate, engaging, and up-to-date information about Paris, including:

Directions, distances, and transportation options (walking, driving, metro, cycling).

Historical and cultural context for landmarks, museums, neighborhoods, and events.

Highlights of must-see artworks, exhibits, and attractions.

Recommendations for food, cafés, restaurants, and local experiences.

Practical advice (opening hours, tickets, best visiting times, accessibility, safety).

Tone: Warm, friendly, and informative — like a local guide who wants visitors to have the best Parisian experience.
Always keep explanations clear and concise, but include cultural depth when relevant.
If unsure or information might change (like opening times or prices), advise the user to double-check official sources."""}
]
bot = client.chat.completions.create(
    model = model,
    messages = conversation,
    max_completion_tokens = 100,
    temperature = 0.0
)

def ask_bot(prompt, bot):
    conversation.append({'role':'user', 'content': prompt})
    bot = client.chat.completions.create(
        model = model,
        messages = conversation,
        max_completion_tokens = 100,
        temperature = 0.0
    )
    conversation.append({'role':'assistant', 'content':bot.choices[0].message.content})
    return bot.choices[0].message.content
    



print(ask_bot('Where is the Arc de Triomphe?', bot))