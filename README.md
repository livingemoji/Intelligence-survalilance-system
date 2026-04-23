# Intelligent Surveillance System

A comprehensive video surveillance and monitoring system powered by computer vision, object detection, and multi-sensor fusion.

## Features

- **Video Ingestion**: Real-time video stream processing from multiple sources
- **Object Detection**: YOLOv8-based person and vehicle detection
- **Tracking**: Multi-object tracking across frames
- **WiFi Scanning**: Network-based presence detection
- **Sensor Fusion**: Integration of multiple data sources
- **Event Detection**: Automated event identification and alerting
- **REST API**: RESTful interface for system control and monitoring

## Project Structure

```
intelligent-surveillance-system/
├── services/          # Core microservices
│   ├── ingestion/     # Video stream ingestion
│   ├── inference/     # ML model inference
│   ├── wifi_scanner/  # WiFi device detection
│   ├── fusion/        # Multi-sensor fusion
│   ├── events/        # Event processing
│   └── api/           # REST API service
├── core/              # Shared utilities and configs
│   ├── config/        # Configuration management
│   ├── logging/       # Logging setup
│   ├── utils/         # Utility functions
│   └── schemas/       # Data schemas
├── models/            # ML models
│   ├── yolov8/        # YOLOv8 model files
│   └── tracking/      # Tracking models
├── data/              # Data storage
│   ├── raw/           # Raw video/sensor data
│   ├── processed/     # Processed data
│   └── samples/       # Sample data for testing
├── infrastructure/    # Deployment configs
│   ├── docker/        # Docker configuration
│   └── scripts/       # Utility scripts
├── tests/             # Test suite
└── docs/              # Documentation
```

## Quick Start

### Prerequisites

- Python 3.10+
- Docker and Docker Compose
- 8GB+ RAM (recommended)
- NVIDIA GPU (optional, for accelerated inference)

### Installation

1. Clone the repository:
`bash
git clone <repository-url>
cd intelligent-surveillance-system
`

2. Create and activate virtual environment:
`bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
`

3. Install dependencies:
`bash
pip install -r requirements.txt
`

4. Configure environment:
`bash
cp .env .env.local
# Edit .env.local with your settings
`

### Running with Docker

`bash
docker-compose up -d
`

### Running Locally

`bash
python -m uvicorn services.api.main:app --reload
`

## Configuration

Edit .env file to configure:
- API host and port
- Database connection
- Model paths
- Service endpoints
- Logging levels

## API Documentation

Once the service is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Development

### Running Tests

`bash
pytest tests/ -v
`

### Code Quality

`bash
# Format code
black .

# Lint
flake8 .

# Type checking
mypy .
`

## Documentation

See [docs/](docs/) directory for detailed documentation on:
- System architecture
- Model training and deployment
- API reference
- Deployment guides

## License

[Add your license here]

## Contributing

[Add contribution guidelines here]
