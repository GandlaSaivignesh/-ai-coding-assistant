# AI Coding Assistant

An AI-powered Coding Assistant built with Python, Large Language Models (OpenAI), and Streamlit. This tool helps developers improve productivity by generating code, explaining existing code, detecting bugs, suggesting optimizations, converting code between languages, and generating documentation and unit tests.

## Features

### Beginner Features
- ✅ **Code Generation**: Generate code from natural language descriptions
- ✅ **Code Explanation**: Explain existing code in simple language
- ✅ **Bug Detection**: Identify bugs and suggest fixes

### Intermediate Features
- ✅ **Code Conversion**: Convert code between programming languages
- ✅ **Documentation Generator**: Generate comprehensive documentation for functions
- ✅ **Unit Test Generator**: Create pytest test cases automatically

### Advanced Features (Future Enhancements)
- ⭐ GitHub Repository Analysis
- ⭐ Pull Request Review
- ⭐ Code Complexity Analysis
- ⭐ AI Pair Programmer

## Project Structure

```
ai-coding-assistant/
├── app.py                  # Streamlit web interface
├── assistant.py            # Core AI logic and API integration
├── server.py               # Flask web server
├── prompts/                # Prompt templates for different tasks
│   ├── code_generation.txt
│   ├── code_explanation.txt
│   ├── bug_detection.txt
│   ├── code_conversion.txt
│   ├── documentation.txt
│   └── unit_tests.txt
├── templates/              # HTML templates for Flask
│   └── index.html
├── static/                 # Static assets (CSS, JS)
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
├── tests/                  # Unit tests for the application
├── screenshots/            # Application screenshots
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── .env                   # Your API key (create this file)
└── README.md             # This file
```

## Installation

### Prerequisites
- Python 3.8 or higher
- OpenAI API Key

### Step 1: Clone or Download the Project

```bash
cd ai-coding-assistant
```

### Step 2: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 3: Set Up Your API Key

1. Copy the `.env.example` file to `.env`:
```bash
copy .env.example .env
```

2. Open the `.env` file and replace `YOUR_OPENAI_API_KEY_HERE` with your actual OpenAI API key:
```
API_KEY=your_actual_api_key_here
```

3. (Optional) Enable mock mode for testing without API quota:
```
MOCK_MODE=true
```

## Usage

### Option 1: Streamlit Interface (Simple)

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

### Option 2: Modern Web Interface (Recommended)

First, install the additional dependencies:
```bash
pip install flask flask-cors
```

Then run the Flask server:
```bash
python server.py
```

The application will open in your default web browser at `http://localhost:5000`

The modern web interface features:
- Beautiful dark theme with gradient backgrounds
- Responsive design for all devices
- Interactive task cards with hover effects
- Real-time loading states
- Copy-to-clipboard functionality
- Example prompts that auto-fill
- Keyboard shortcuts (Ctrl+Enter to generate)

### Using the Assistant

1. **Select a Task** from the dropdown menu:
   - Generate Code
   - Explain Code
   - Detect Bugs
   - Convert Code
   - Generate Documentation
   - Generate Unit Tests

2. **Enter your prompt or code** in the text area

3. **For Code Conversion**, specify the source and target languages

4. **Click "Generate"** to get the AI response

### Example Prompts

**Generate Code:**
```
Write a Python function to check if a number is prime.
```

**Explain Code:**
```
for i in range(5): print(i)
```

**Detect Bugs:**
```
numbers = [1,2,3]
print(numbers[5])
```

**Convert Code:**
```
Source: Python
Target: JavaScript
Code: [x**2 for x in range(10)]
```

**Generate Documentation:**
```
def calculate_area(length, width):
    return length * width
```

**Generate Unit Tests:**
```
def is_even(num):
    return num % 2 == 0
```

## Architecture

The system follows this flow:

```
User Prompt / Code → Prompt Engineering → LLM API → Generated Response → Display
```

### Components

1. **Prompt Engineering**: Well-crafted prompt templates guide the LLM to produce accurate responses
2. **Context Management**: Prompts are loaded dynamically based on the selected task
3. **API Integration**: OpenAI API handles the actual code generation and analysis
4. **User Interface**: Streamlit and Flask provide intuitive web interfaces

## Technologies Used

- **Python**: Core programming language
- **OpenAI API**: Large Language Model for code generation and analysis
- **Streamlit**: Web application framework (simple interface)
- **Flask**: Web framework for modern interface
- **python-dotenv**: Environment variable management

## Skills Demonstrated

- **Generative AI**: LLM integration, prompt engineering, context management
- **Software Development**: Code analysis, debugging, refactoring, documentation
- **Python**: API integration, file handling, JSON processing
- **Deployment**: Streamlit and Flask web applications

## Deployment Options

You can deploy this application using:
- **Render**: https://render.com
- **Railway**: https://railway.app
- **Hugging Face Spaces**: https://huggingface.co/spaces

## Mini Challenge Ideas

Take this project to the next level by adding:

1. **GitHub Repository Upload and Analysis**: Allow users to upload entire repositories for analysis
2. **Code Quality Scoring**: Implement metrics to rate code quality
3. **Automatic Refactoring Suggestions**: Suggest improvements for code structure and efficiency
4. **Multi-file Project Support**: Handle projects with multiple interconnected files
5. **Real-time Code Editor Integration**: Integrate with a code editor for live assistance

## Interview Questions

**Q1: What is prompt engineering?**
A: Prompt engineering is the process of designing effective instructions that guide an LLM to produce accurate, relevant, and high-quality responses.

**Q2: Why are LLMs effective for code generation?**
A: LLMs are trained on large collections of code and documentation, enabling them to understand programming patterns, syntax, and common software engineering practices.

**Q3: Can an AI Coding Assistant replace developers?**
A: No. It accelerates development by assisting with coding, debugging, documentation, and testing, but developers are still responsible for validating, integrating, and maintaining the final solution.

**Q4: How can you improve the quality of AI-generated code?**
A: By providing clear prompts, including sufficient context, specifying coding standards, requesting explanations, and validating the generated code with tests and reviews.

## License

This project is open source and available for educational purposes.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.
