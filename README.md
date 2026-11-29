
# Arabic Text Analyzer

A Python-based tool that reads Arabic text from a CSV file, cleans the text, and generates a JSON report containing the total word count and the 20 most frequent words.

The project supports three interfaces:

- Command Line Interface (CLI).
- REST API built with FastAPI.
- Interactive web interface built with Streamlit.

## Features

- Read Arabic text from a CSV file.
- Remove emojis, punctuation, and Arabic diacritics.
- Normalize Arabic Alef characters and remove Tatweel.
- Count the total number of words.
- Find the 20 most frequent words.
- Export the results to a JSON file.
- Upload CSV files through a REST API.
- Return analysis results as a JSON response.
- Validate uploaded files and handle invalid requests.
- Automatically manage temporary uploaded files.
- Test API endpoints using Swagger UI.
- Perform automated API testing using Pytest.
- Upload and analyze CSV files through a web interface.
- Display analysis results using interactive charts and tables.
- Download the analysis report as a JSON file.
- Handle server connection errors in the frontend.

## Technologies

- Python
- FastAPI
- Uvicorn
- Emoji
- Swagger UI
- Pytest
- HTTPX
- Streamlit
- Pandas
- Requests

## Requirements

- Python 3
- emoji
- fastapi
- uvicorn
- python-multipart
- pytest
- httpx
- streamlit
- pandas
- requests

## Installation

1. Clone or download the project.
2. Open the project folder in a terminal.
3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

5. Install the required packages:

```bash
python -m pip install -r requirements.txt
```

## CLI Usage

Run the program:

```bash
python main.py
```

The program reads `ar_text_data.csv` and generates `report.json`.

The CSV file must contain a column named `text`.

## API Usage

Start the FastAPI server:

```bash
uvicorn api:app --reload
```

The server will be available at:

http://127.0.0.1:8000

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Check if the API is running |
| POST | /analyze | Upload and analyze a CSV file |

## Testing with Swagger UI

1. Start the FastAPI server.
2. Open http://127.0.0.1:8000/docs
3. Select the POST /analyze endpoint.
4. Click Try it out.
5. Upload a CSV file.
6. Click Execute.
7. View the JSON response.

## Web Interface (Streamlit)

The project includes an interactive frontend built with Streamlit and connected to the FastAPI backend.

### Frontend Features

- CSV file upload.
- Text analysis button.
- Total word count display.
- Horizontal bar chart sorted by word frequency.
- Interactive word frequency table.
- JSON report download.
- Success and error messages.
- Server connection error handling.

### Running the Web Interface

1. Open the first terminal and start the FastAPI backend:

```bash
uvicorn api:app --reload
```

2. Open a second terminal, activate the virtual environment, and start the Streamlit frontend:

```bash
python -m streamlit run frontend.py
```

3. Open the web interface:

http://localhost:8501

4. Upload a CSV file.
5. Click Analyze Text.
6. View the analysis results.
7. Download the JSON report.

Both the frontend and backend must be running at the same time.

## Project Architecture

```text
User
  |
Streamlit Frontend (frontend.py)
  |
HTTP Request (POST /analyze)
  |
FastAPI Backend (api.py)
  |
Text Cleaning and Analysis (main.py)
  |
JSON Response
  |
Charts, Tables, and Downloadable Report
```

## Output

The generated JSON report contains:

- `total_words`: Total number of words after cleaning.
- `top_20_words`: The 20 most frequent words and their frequencies.

Example response (shortened):

```json
{
    "total_words": 456,
    "top_20_words": [
        ["في", 14],
        ["من", 11]
    ]
}
```

## Error Handling

The API validates uploaded files before processing them.

| Status Code | Description |
|-------------|-------------|
| 200 | Successful analysis |
| 400 | Invalid file extension |
| 400 | Empty uploaded file |
| 400 | Missing required text column |
| 422 | Missing required file upload |

The frontend also handles:

- Backend connection failures.
- Request timeouts.
- Unexpected request errors.
- API validation error messages.

## Project Files

- `main.py` — Core text cleaning and analysis functions, and CLI execution.
- `api.py` — FastAPI server, API endpoints, and file validation.
- `frontend.py` — Streamlit web interface and backend integration.
- `test_api.py` — Automated API test cases.
- `ar_text_data.csv` — Input CSV dataset.
- `requirements.txt` — Required external libraries.
- `report.json` — Generated CLI analysis report.
- `README.md` — Project documentation.
- `.gitignore` — Files excluded from version control.

## Automated API Testing

The project includes automated API tests using Pytest and FastAPI TestClient.

### Test Cases

- Home endpoint validation.
- Valid CSV file upload and analysis.
- Invalid file extension handling.
- Empty file handling.
- Missing text column handling.
- Arabic text cleaning and word count accuracy.

### Running Tests

To run all automated tests:

```bash
python -m pytest -v
```

### Test Results

- Total Tests: 6
- Passed: 6
- Failed: 0
- Success Rate: 100%
- Latest Execution Time: 0.40 seconds

## Deployment Status

The frontend and backend currently run locally.
Cloud deployment has not been implemented.
