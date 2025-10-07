# Weather Application - GitOps Setup

This repository contains the Weather Application with complete GitOps deployment setup.

## Repository Structure

```
weather/
├── README.md                 # This file
├── app.py                    # Flask weather application
├── requirements.txt          # Python dependencies
├── static/                   # Static files (CSS, images)
├── templates/               # HTML templates
├── k8s/                     # Kubernetes manifests
│   └── weather.yaml
└── helm-chart/              # Helm chart for GitOps deployment
    ├── Chart.yaml
    ├── values.yaml
    └── templates/
        ├── deployment.yaml
        ├── service.yaml
        └── ...
```

## Application

A Flask-based weather application that:
- Takes city/country input from users
- Fetches coordinates using Open-Meteo Geocoding API
- Retrieves weather forecast data
- Displays 7-day weather forecast

## GitOps Deployment

This repository is configured for GitOps deployment with ArgoCD:

### Helm Chart
- **Chart Name**: weather-app
- **Image**: `itayherz1/weather:latest`
- **Replicas**: 2
- **Service Type**: LoadBalancer
- **Port**: 80 (external) -> 5000 (container)

### ArgoCD Configuration
The application is deployed using ArgoCD with:
- **Repository**: This GitHub repository
- **Path**: `helm-chart`
- **Target Revision**: `main`
- **Sync Policy**: Automated with self-healing

## How GitOps Works

1. **Code Changes**: Push changes to this repository
2. **Image Build**: CI/CD pipeline builds new Docker image
3. **Helm Chart Update**: Pipeline updates `helm-chart/values.yaml` with new image tag
4. **ArgoCD Sync**: ArgoCD detects changes and automatically deploys
5. **Application Update**: New version is deployed automatically

## Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

## Deployment

### Manual Deployment
```bash
# Using Helm directly
helm install weather-app ./helm-chart

# Using kubectl
kubectl apply -f k8s/weather.yaml
```

### GitOps Deployment
1. Push changes to this repository
2. ArgoCD automatically syncs and deploys updates

## Environment Variables

- No environment variables required
- Uses public APIs (Open-Meteo)

## API Endpoints

- `GET /` - Home page with city input form
- `POST /weather` - Weather forecast for specified city

## Dependencies

- Flask 3.1.1
- Requests 2.32.4
- Python 3.x

## License

This project is for educational purposes.