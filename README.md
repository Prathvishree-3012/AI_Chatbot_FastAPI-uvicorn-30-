# AI_Chatbot_FastAPI-uvicorn-30-
# AI Chatbot using FastAPI and Google Gemini

A simple AI chatbot backend built with **Python**, **FastAPI**, and the
**Google Gemini API**. The application provides REST API endpoints for
sending messages, maintaining conversation history across multiple
turns, and clearing a conversation.

## Features

-   Integrates with Google's Gemini API to generate responses.
-   Maintains conversation history using a `ConversationManager`.
-   Supports multiple conversations using unique conversation IDs.
-   Uses FastAPI to expose REST API endpoints.
-   Validates incoming chat requests with Pydantic.
-   Loads the Gemini API key from a `.env` file.
-   Includes an endpoint to clear a conversation.

## Tech Stack

-   Python
-   FastAPI
-   Uvicorn
-   Google Gen AI Python SDK (`google-genai`)
-   Pydantic
-   python-dotenv

## Project Structure

``` text
AI_Chatbot/
│
├── .venv/                 # Python virtual environment
├── .env                   # Gemini API key (do not commit this file)
├── main.py                # FastAPI application and API endpoints
├── conversation.py        # Conversation history management
└── requirements.txt       # Project dependencies
```

## Setup and Installation

### 1. Clone the repository

``` bash
git clone <your-repository-url>
cd AI_Chatbot
```

If you already have the project folder, open that folder in VS Code and
use its terminal.

### 2. Create and activate a virtual environment

**Windows PowerShell:**

``` powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you may need to allow locally created
scripts for your current user:

``` powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Then activate the environment again.

### 3. Install dependencies

``` bash
pip install fastapi uvicorn google-genai python-dotenv
```

You can also install from the dependency file:

``` bash
pip install -r requirements.txt
```

### 4. Configure your Gemini API key

Create a file named `.env` in the project root:

``` env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the example value with your own Gemini API key. Keep this key
private. Do not paste it into source code or commit the `.env` file to
GitHub.

### 5. Run the application

From the project directory, with the virtual environment activated, run:

``` bash
python -m uvicorn main:app --reload
```

The API will be available at:

``` text
http://127.0.0.1:8000
```

Interactive API documentation (Swagger UI):

``` text
http://127.0.0.1:8000/docs
```

## API Endpoints

  ---------------------------------------------------------------------------
  Method                  Endpoint                    Description
  ----------------------- --------------------------- -----------------------
  GET                     `/`                         Checks whether the
                                                      chatbot backend is
                                                      running.

  POST                    `/chat`                     Sends a message to
                                                      Gemini and returns the
                                                      AI response.

  DELETE                  `/chat/{conversation_id}`   Clears the stored
                                                      history for the
                                                      specified conversation.
  ---------------------------------------------------------------------------

### 1. Check the application

**Request**

``` http
GET /
```

**Example response**

``` json
{
  "message": "My AI Chatbot is running!"
}
```

### 2. Send a chat message

**Request**

``` http
POST /chat
```

**Request body for a new conversation**

``` json
{
  "message": "Hi, my name is Prathvi. What is your name?"
}
```

The `conversation_id` is optional. If it is omitted, the backend creates
a new unique ID and returns it in the response.

**Example response**

``` json
{
  "conversation_id": "generated-conversation-id",
  "user_message": "Hi, my name is Prathvi. What is your name?",
  "ai_response": "Hello Prathvi! I am your AI assistant."
}
```

The actual AI response will vary.

### 3. Continue an existing conversation

To continue the same conversation, send the `conversation_id` returned
by the first request.

**Request body**

``` json
{
  "message": "What is my name?",
  "conversation_id": "generated-conversation-id"
}
```

The backend retrieves the history associated with that ID and sends it
to Gemini along with the new message. This gives the model context from
earlier turns.

### 4. Clear a conversation

**Request**

``` http
DELETE /chat/generated-conversation-id
```

Replace the example ID with the actual conversation ID.

**Example response**

``` json
{
  "message": "Conversation cleared!"
}
```

## How It Works

1.  The client sends a message to the `POST /chat` endpoint.
2.  FastAPI validates the request using the `ChatRequest` Pydantic
    model.
3.  The backend uses the supplied conversation ID or generates a new one
    with `uuid`.
4.  `ConversationManager` stores the user's message.
5.  The backend retrieves the conversation history for that ID.
6.  The history is sent to the configured Gemini model using the Google
    Gen AI SDK.
7.  Gemini generates a response.
8.  The assistant response is added to the conversation history.
9.  FastAPI returns the conversation ID, user's message, and AI response
    as JSON.

## Configuration Notes

The Gemini model is selected in `main.py` in the `generate_content()`
call. The example project code uses:

``` python
model="gemini-3.8-flash"
```

Use a model name that is currently available to your Gemini API key and
supported by the Google Gen AI SDK. Model availability and service
capacity can change. Temporary API errors such as `503 UNAVAILABLE` may
indicate that the service is temporarily busy.

## Important Limitations

-   Conversation history is stored in application memory by the
    `ConversationManager`; it is not saved to a database.
-   Conversation history is lost when the backend process restarts.
-   The context-size management in the conversation manager is an
    approximate character-based estimate, not an exact Gemini token
    count.
-   This project currently provides a backend API and Swagger
    documentation. A separate frontend (for example, a Streamlit
    interface) is not included.

## Security

-   Keep `.env` private and never commit API keys.
-   Add `.env` and `.venv/` to `.gitignore`.
-   Do not expose your Gemini API key in frontend code or public
    repositories.

Example `.gitignore`:

``` gitignore
.venv/
.env
__pycache__/
*.py[cod]
```

## Future Improvements

-   Add a Streamlit or web-based chat interface.
-   Store conversation history in a database for persistence.
-   Improve token counting and context-window trimming.
-   Add more detailed API error handling and logging.
-   Add automated tests for the API endpoints.

## Author

**Prathvi Shree**
