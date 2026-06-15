# Zero-Config_Mock_API_Server

A rapid prototyping tool that spins up a local HTTP server based entirely on a directory structure or a single configuration file, allowing you to mock third-party dependencies or APIs while debugging an app offline.

## Key Features

1. **Dynamic Routing**: Based on the folder structure (e.g., placing a `users.json` file inside an `/api/v1/` directory automatically serves that data at `/api/v1/users`).
2. **Support for Dynamic Behaviors**: Specify a latency multiplier in the headers to test how your main application handles slow network responses or timeouts.

## Tech Stack

- **FastAPI**: A modern, fast (high-performance) web framework for building APIs with Python 3.7+ based on standard Python type hints.
- **Pathlib**: The built-in `pathlib` module in Python, which provides a more intuitive and object-oriented approach to file system operations.
- **YAML Configuration**: For storing configuration settings, such as latency multipliers.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/ShaharZohar/Zero-Config_Mock_API_Server.git
   ```

2. Navigate to the project directory:
   ```bash
   cd Zero-Config_Mock_API_Server
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the server:
   ```bash
   python src/main.py
   ```

## Usage

1. Place your mock data files in the appropriate directories under `src/api/v1/`.
2. Modify the `mock_api_config.yaml` file to configure latency multipliers or other settings.
3. Access your mock API endpoints using a tool like Postman or curl.

## Contributing

Feel free to contribute by submitting issues, pull requests, or suggestions. 

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
# Zero-Config_Mock_API_Server
