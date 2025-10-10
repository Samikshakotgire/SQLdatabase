# Conversational Database Assistant

## Chat with SQL Database using LangChain and Streamlit

This project demonstrates an interactive chat interface for querying SQL databases using natural language. It leverages [LangChain](https://python.langchain.com/) for language model integration and [Streamlit](https://streamlit.io/) for the web interface. The application supports both SQLite and MySQL databases.

## Features

- **Natural Language to SQL**: Ask questions in plain English and get answers from your database.
- **Supports Multiple Databases**: Easily switch between a local SQLite database (`student.db`) and a remote MySQL database.
- **Modern LLM Integration**: Utilizes the Groq API with Llama3-8b-8192 for advanced language understanding.
- **Session Management**: Maintains chat history for each session.
- **Secure Credentials Handling**: Database and API credentials are entered securely via the UI.

## Technologies Used

- **Python**
- **Streamlit**: For building the interactive web app.
- **LangChain**: For LLM-powered SQL agent capabilities.
- **SQLAlchemy**: For database connectivity.
- **SQLite / MySQL**: As backend databases.

## Project Structure

- [`app.py`](app.py): Main application file with Streamlit UI and LangChain integration.
- [`sqlite.py`](sqlite.py): Script to initialize and populate the SQLite database (`student.db`).

## Example Use Cases

- Query student records using natural language.
- Switch between SQLite and MySQL databases seamlessly.
- Demonstrates secure and interactive database access for educational or prototyping purposes.
