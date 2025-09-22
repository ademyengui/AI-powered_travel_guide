# AI-Powered Travel Guide for Paris

An intelligent travel guide chatbot that provides personalized recommendations and detailed information about Paris, France. Powered by OpenAI's GPT-4 model, this application acts as your knowledgeable local guide.

## Features

- **Comprehensive Paris Information**: Get details about landmarks, museums, neighborhoods, and cultural sites
- **Transportation Guidance**: Directions, distances, and transportation options (walking, driving, metro, cycling)
- **Cultural Context**: Historical and cultural background for attractions and events
- **Local Recommendations**: Food, cafés, restaurants, and authentic local experiences
- **Practical Advice**: Opening hours, ticket information, best visiting times, accessibility, and safety tips
- **Conversational Interface**: Natural language interaction for easy travel planning

## Prerequisites

- Python 3.7 or higher
- OpenAI API key

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/AI-powered_travel_guide.git
   cd AI-powered_travel_guide
   ```

2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your OpenAI API key:
   - Copy `.env.example` to `.env`
   - Add your OpenAI API key to the `.env` file:
     ```
     OPENAI_API_KEY=your_api_key_here
     ```

## Usage

Run the travel guide:
```bash
python main.py
```

The application will start with a sample query about the Arc de Triomphe. You can modify the `ask_bot()` function call at the bottom of `main.py` to ask different questions.

### Example Queries

- "Where is the Arc de Triomphe?"
- "What are the best museums in Paris?"
- "How do I get from the Eiffel Tower to the Louvre?"
- "Recommend some authentic French restaurants in Montmartre"
- "What's the best time to visit Sacré-Cœur?"

## Project Structure

```
AI-powered_travel_guide/
├── main.py              # Main application file
├── README.md           # Project documentation
├── requirements.txt    # Python dependencies
├── .env.example       # Environment variables template
└── .gitignore         # Git ignore rules
```

## Configuration

The travel guide is specifically configured for Paris and includes:
- Warm, friendly, and informative tone
- Cultural depth and local insights
- Practical travel advice
- Safety and accessibility considerations

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Disclaimer

While this travel guide provides helpful information, always double-check official sources for current opening hours, prices, and other details that may change frequently.

## Support

If you encounter any issues or have questions, please open an issue on GitHub.
