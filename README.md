# Fibonacci Sequence Generator

A web application that generates Fibonacci sequences with a clean, responsive interface.

![Fibonacci Generator Screenshot](screenshot.png)

## Features

- Generate Fibonacci sequences with up to 100 terms
- Responsive design that works on all devices
- Modern UI with smooth animations
- Copy results to clipboard
- View sequence details

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/fibonacci-generator.git
   cd fibonacci-generator
   ```

2. **Create and activate a virtual environment** (recommended)
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Run the development server**
   ```bash
   python manage.py runserver
   ```

2. **Open your web browser** and navigate to:
   ```
   http://127.0.0.1:8000/
   ```

## Usage

1. Enter the number of terms you want to generate (1-100)
2. Click the "Generate" button
3. View the generated Fibonacci sequence
4. Use the copy button to copy the sequence to your clipboard

## Project Structure

```
fibonacci-generator/
├── fibonacci/               # Main app directory
│   ├── migrations/          # Database migrations
│   ├── static/              # Static files (CSS, JS, images)
│   ├── templates/           # HTML templates
│   ├── __init__.py
│   ├── admin.py             # Admin configuration
│   ├── apps.py              # App configuration
│   ├── models.py            # Database models
│   ├── tests.py             # Test cases
│   ├── urls.py              # URL routing
│   └── views.py             # Request handlers
├── fibonacci_project/        # Project configuration
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL configuration
│   └── wsgi.py
├── manage.py                # Django management script
└── requirements.txt         # Project dependencies
```

## Customization

You can customize the application by modifying the following:

- **Colors**: Edit the CSS variables in `templates/base.html`
- **Maximum terms**: Change the limit in `fibonacci/views.py`
- **Styling**: Modify the CSS in the `<style>` section of `templates/base.html`

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
"# Fibonacci-Generator" 
