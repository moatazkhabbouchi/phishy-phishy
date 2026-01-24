# Phishing Website Detection

This project is a web application for detecting phishing websites using machine learning algorithms and large language model (LLM) analysis. It analyzes URLs based on various features to determine if they are legitimate or phishing attempts.

## Features

- URL feature extraction and analysis using scikit-learn models
- Detailed LLM-based analysis for better accuracy
- User-friendly Streamlit interface
- Docker support for easy deployment

## Screenshots

### Screenshot 1

![Screenshot 1](screenshots/1.png)

### Screenshot 2

![Screenshot 2](screenshots/2.png)

## Usage

### Prerequisites

- Docker installed on your system
- Groq API key (sign up at [Groq](https://groq.com/) if you don't have one)

### Setup

1. Clone the repository:

   ```bash
   git clone <repository-url>
   cd phishing-detec
   ```

2. Create a `.env` file in the root directory of the project and add your Groq API key:

   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

3. Build the Docker image:

   ```bash
   docker build -t phishing-detec .
   ```

4. Run the container:

   ```bash
   docker run -p 8501:8501 phishing-detec
   ```

5. Open your browser and go to `http://localhost:8501` to access the application.

## Accuracy Note

The machine learning algorithms used in this project are not 100% accurate due to the limited dataset used for training. For example, URLs like `www.facebo0k` (a common phishing attempt mimicking Facebook) may be incorrectly detected as legitimate by the ML model alone. To address this, we have integrated detailed LLM analysis that provides additional insights to help users determine if a website is truly legitimate or a phishing attempt.

## Project Structure

- `app/`: Contains the main application code
  - `interface.py`: Streamlit web interface
  - `llm.py`: LLM analysis module
  - `parser.py`: URL parsing and feature extraction
  - `requirements.txt`: Python dependencies
- `models/`: Pre-trained ML models
- `screenshots/`: Screenshots of the application
- `Dockerfile`: Docker configuration

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License.
