# Browser Control Web Service - Django

A Django-based RESTful web service that allows you to interact with web browsers (Google Chrome, Mozilla Firefox, and Safari) on macOS. This project follows a clean architecture pattern with controllers, serializers, and views.


## 🚀 Features

- **Start Browser**: Launch a browser with a specific URL
- **Stop Browser**: Terminate running browser processes
- **Get Active Tab URL**: Retrieve the URL of the active tab in a browser
- **Cleanup Browser**: Clear browser cache, history, and session data



## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Setup Project
```bash
python3 scripts/setup_and_test.py setup
```

### 3. Run Server
```bash
python3 scripts/setup_and_test.py run
```

### 4. Test Endpoints
```bash
python3 scripts/setup_and_test.py test
```

## 📡 API Endpoints

### Start Browser
```bash
GET /start/?browser={browser}&url={url}
```

**Parameters:**
- `browser`: Browser name (`chrome`, `firefox`, `safari`)
- `url`: URL to open

**Example:**
```bash
curl "http://localhost:8000/start/?browser=chrome&url=https://www.google.com"
```

**Response:**
```json
{
    "message": "Started chrome with URL: https://www.google.com",
    "browser": "chrome",
    "url": "https://www.google.com"
}
```

### Stop Browser
```bash
GET /stop/?browser={browser}
```

**Parameters:**
- `browser`: Browser name (`chrome`, `firefox`, `safari`)

**Example:**
```bash
curl "http://localhost:8000/stop/?browser=chrome"
```

**Response:**
```json
{
    "message": "Stopped chrome browser",
    "killed_pids": [12345, 12346]
}
```

### Get Active Tab URL
```bash
GET /geturl/?browser={browser}
```

**Parameters:**
- `browser`: Browser name (`chrome`, `firefox`, `safari`)

**Example:**
```bash
curl "http://localhost:8000/geturl/?browser=chrome"
```

**Response:**
```json
{
    "browser": "chrome",
    "active_url": "https://www.google.com"
}
```

### Cleanup Browser
```bash
GET /cleanup/?browser={browser}
```

**Parameters:**
- `browser`: Browser name (`chrome`, `firefox`, `safari`)

**Example:**
```bash
curl "http://localhost:8000/cleanup/?browser=chrome"
```

**Response:**
```json
{
    "message": "Cleaned up chrome browser data",
    "cleaned_items": [
        "File: /Users/username/Library/Application Support/Google/Chrome/Default/Cookies",
        "Directory: /Users/username/Library/Caches/Google/Chrome"
    ]
}
```

## 🧪 Testing

Run the test suite:
```bash
python3 manage.py test
```

Or use the testing script:
```bash
python3 scripts/setup_and_test.py test
```

## 🔧 Development

### Project Structure Benefits

1. **Separation of Concerns**: Controllers handle business logic, views handle HTTP, serializers handle data formatting
2. **Reusability**: Utility functions in `libs/` can be shared across the application
3. **Maintainability**: Constants are centralized and easy to update
4. **Testability**: Each layer can be tested independently
5. **Scalability**: Easy to add new apps following the same pattern

### Adding New Features

1. **Add constants** in `constants/browser_constants.py`
2. **Add utilities** in `libs/browser_utils.py`
3. **Add business logic** in `apps/browser_control/controllers.py`
4. **Add serializers** in `apps/browser_control/serializers.py`
5. **Add views** in `apps/browser_control/views.py`
6. **Add URLs** in `apps/browser_control/urls.py`

## 🐳 Docker Support

The project includes Docker support for deployment:

```bash
# Build the image
docker build -t browser-control .

# Run the container
docker run -p 8000:8000 browser-control
```

## 📝 Error Handling

All endpoints return appropriate HTTP status codes:

- `200 OK`: Successful operation
- `400 Bad Request`: Invalid parameters or unsupported browser
- `500 Internal Server Error`: Server-side errors

Error responses follow a consistent format:
```json
{
    "error": "Error description"
}
```

## 🔒 Security Considerations

- Input validation for browser names and URLs
- Error handling for failed operations
- CSRF exemption for API endpoints (consider adding authentication for production)

## 🌐 Platform Support

This implementation is specifically designed for macOS due to:
- Use of `open -a` command for launching applications
- AppleScript integration for browser interaction
- macOS-specific file paths for browser data

## 📄 License

This project is for educational and development purposes.

## 🤝 Contributing

1. Follow the existing code structure
2. Add tests for new features
3. Update documentation
4. Use the established patterns (controllers, serializers, views)
