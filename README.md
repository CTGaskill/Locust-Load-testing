# Locust Load Testing

A comprehensive template for load testing web applications using [Locust](https://locust.io/), an open-source load testing tool written in Python.

## Table of Contents

- [Installation](#installation)
- [Quick Start](#quick-start)
- [Running Locust](#running-locust)
- [Docker Usage](#docker-usage)
- [Customizing the Template](#customizing-the-template)
- [Adding More Request Types](#adding-more-request-types)
- [Interpreting Results](#interpreting-results)
- [Best Practices](#best-practices)
- [Advanced Usage](#advanced-usage)

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Install Dependencies

```bash
pip install -r requirements.txt
```

Or install Locust directly:

```bash
pip install locust
```

## Quick Start

1. **Update the target host** in `locustfile.py`:
   ```python
   host = "https://your-application.com"
   ```

2. **Customize the endpoints** to match your application's URLs

3. **Run Locust** (see [Running Locust](#running-locust) below)

## Running Locust

Locust can be run in two modes: Web UI (interactive) and headless (command-line).

### Web UI Mode (Recommended for Beginners)

Start Locust with the web interface:

```bash
locust
```

Then open your browser and navigate to:
- **URL**: http://localhost:8089
- Configure:
  - **Number of users**: Total number of concurrent users to simulate
  - **Spawn rate**: How many users to start per second
  - **Host**: The base URL of your application (if not set in `locustfile.py`)

Click "Start swarming" to begin the test.

### Headless Mode (Command-Line)

Run Locust without the web UI:

```bash
locust --headless -u 100 -r 10 -t 5m --host https://your-application.com
```

Parameters:
- `--headless`: Run without web UI
- `-u` or `--users`: Number of concurrent users
- `-r` or `--spawn-rate`: Users to spawn per second
- `-t` or `--run-time`: Test duration (e.g., `5m`, `1h`, `30s`)
- `--host`: Base URL (optional if set in `locustfile.py`)

### Export Results

Save test results to CSV:

```bash
locust --headless -u 100 -r 10 -t 5m --csv=results
```

This creates:
- `results_stats.csv`: Request statistics
- `results_stats_history.csv`: Time-series data
- `results_failures.csv`: Failed requests

## Docker Usage

### Build the Image

```bash
docker build -t locust-load .
```

### Run the Locust Web UI

```bash
docker run --rm -p 8089:8089 locust-load
```

The container exposes the Locust web UI on port `8089` and uses the bundled `locustfile.py`. Override the host or other flags with the `LOCUST_OPTS` environment variable:

```bash
docker run --rm -p 8089:8089 \
  -e LOCUST_OPTS="--host https://your-application.com -u 100 -r 10" \
  locust-load
```

### Inject a Custom locustfile

Mount your own `locustfile.py` and point Locust to it via `LOCUSTFILE_PATH`:

```bash
docker run --rm -p 8089:8089 \
  -v $(pwd)/custom_locustfile.py:/mnt/locustfile.py \
  -e LOCUSTFILE_PATH=/mnt/locustfile.py \
  locust-load
```

You can also mount an entire directory of test assets:

```bash
docker run --rm -p 8089:8089 \
  -v $(pwd)/tests:/app/tests \
  -e LOCUSTFILE_PATH=/app/tests/locustfile.py \
  locust-load
```

### Run Headless in Docker

```bash
docker run --rm \
  -e LOCUST_OPTS="--headless -u 100 -r 10 -t 5m --host https://your-application.com" \
  locust-load
```

Use `--network host` (Linux) or additional `-p` flags if your target is accessible only within a private network.

## Docker Compose Usage

Docker Compose provides a simpler way to manage and run Locust containers with configuration files.

### Prerequisites

- Docker Compose v2.0+ (or Docker Desktop which includes Compose)

### Basic Usage

Start Locust with the default configuration:

```bash
docker-compose up
```

Or run in detached mode:

```bash
docker-compose up -d
```

Access the Locust Web UI at http://localhost:8089

Stop the container:

```bash
docker-compose down
```

### Using Environment Variables

Set environment variables in your shell or use a `.env` file:

```bash
# Set target host
export TARGET_HOST=https://your-application.com

# Set Locust options (e.g., for headless mode)
export LOCUST_OPTS="--headless -u 100 -r 10 -t 5m"

# Run with environment variables
docker-compose up
```

Or create a `.env` file:

```env
TARGET_HOST=https://your-application.com
LOCUST_OPTS=--headless -u 100 -r 10 -t 5m
```

### Inject a Custom locustfile

Uncomment and modify the volume mount in `docker-compose.yml`:

```yaml
volumes:
  - ./custom_locustfile.py:/app/custom_locustfile.py:ro
```

Then set the `LOCUSTFILE_PATH` environment variable:

```bash
export LOCUSTFILE_PATH=/app/custom_locustfile.py
docker-compose up
```

Or mount a directory with multiple test files:

```yaml
volumes:
  - ./tests:/app/tests:ro
```

```bash
export LOCUSTFILE_PATH=/app/tests/locustfile.py
docker-compose up
```

### Run Headless Mode

Uncomment the `command` line in `docker-compose.yml` or override it:

```bash
docker-compose run --rm locust locust -f "$LOCUSTFILE_PATH" --headless -u 100 -r 10 -t 5m
```

Or modify the service in `docker-compose.yml`:

```yaml
services:
  locust:
    # ... other config ...
    command: locust -f "$LOCUSTFILE_PATH" --headless $LOCUST_OPTS
```

### Distributed Setup (Master + Workers)

For large-scale load testing, use the distributed setup example in `docker-compose.yml`:

1. Uncomment the distributed setup section in `docker-compose.yml`
2. Adjust the number of worker replicas as needed
3. Start the cluster:

```bash
docker-compose up
```

This will start:
- 1 master node with Web UI on port 8089
- Multiple worker nodes (configurable via `replicas`)

### Rebuild After Changes

If you modify the Dockerfile or requirements.txt:

```bash
docker-compose build
docker-compose up
```

Or rebuild and start in one command:

```bash
docker-compose up --build
```

### View Logs

View logs from the running container:

```bash
docker-compose logs -f locust
```

### Comparison: Docker vs Docker Compose

| Feature | Docker Run | Docker Compose |
|---------|-----------|----------------|
| Configuration | Command-line flags | YAML file |
| Environment Variables | `-e` flags | `.env` file or `environment:` section |
| Volume Mounts | `-v` flags | `volumes:` section |
| Multiple Services | Manual coordination | Automatic service management |
| Best For | Quick one-off tests | Repeated use, team sharing |

## Customizing the Template

### 1. Update the Host

Edit the `host` variable in `locustfile.py`:

```python
class UserBehavior(HttpUser):
    host = "https://your-application.com"
```

### 2. Modify Endpoints

Update the GET request endpoints to match your application:

```python
@task(3)
def get_homepage(self):
    with self.client.get("/", catch_response=True, name="Homepage") as response:
        # Your validation logic
        pass
```

### 3. Adjust Task Weights

Task weights determine how often each task is executed relative to others:
- `@task(3)`: Executed 3 times more often than `@task(1)`
- `@task(1)`: Base frequency
- Tasks without weight: Same as `@task(1)`

### 4. Configure Wait Time

Adjust the time between tasks (simulates user think time):

```python
# Wait between 1 and 3 seconds (random)
wait_time = between(1, 3)

# Or use a constant wait time
wait_time = constant(2)

# Or use a custom wait function
def wait_time(self):
    return random.expovariate(1)
```

### 5. Add Authentication

Use `on_start()` to handle login:

```python
def on_start(self):
    response = self.client.post("/login", json={
        "username": "testuser",
        "password": "testpass"
    })
    self.token = response.json().get("token")
    self.client.headers.update({"Authorization": f"Bearer {self.token}"})
```

## Adding More Request Types

### POST Request

Uncomment and customize the POST example in `locustfile.py`:

```python
@task(1)
def create_resource(self):
    payload = {
        "name": "Test Resource",
        "description": "Created by load test"
    }
    headers = {"Content-Type": "application/json"}
    
    with self.client.post(
        "/api/v1/resources",
        json=payload,
        headers=headers,
        catch_response=True,
        name="Create Resource"
    ) as response:
        if response.status_code in [200, 201]:
            response.success()
        else:
            response.failure(f"Expected 200/201, got {response.status_code}")
```

### PUT Request

```python
@task(1)
def update_resource(self):
    resource_id = "123"
    payload = {"name": "Updated Resource"}
    
    with self.client.put(
        f"/api/v1/resources/{resource_id}",
        json=payload,
        catch_response=True,
        name="Update Resource"
    ) as response:
        if response.status_code == 200:
            response.success()
        else:
            response.failure(f"Expected 200, got {response.status_code}")
```

### DELETE Request

```python
@task(1)
def delete_resource(self):
    resource_id = "123"
    
    with self.client.delete(
        f"/api/v1/resources/{resource_id}",
        catch_response=True,
        name="Delete Resource"
    ) as response:
        if response.status_code in [200, 204]:
            response.success()
        else:
            response.failure(f"Expected 200/204, got {response.status_code}")
```

## Interpreting Results

### Key Metrics in Locust Web UI

1. **Total Requests**: Total number of requests made
2. **Failures**: Number of failed requests
3. **Requests/s**: Requests per second (throughput)
4. **Response Time (ms)**:
   - **Median**: 50th percentile
   - **95%ile**: 95% of requests completed within this time
   - **99%ile**: 99% of requests completed within this time
5. **Average Response Time**: Mean response time
6. **Min/Max Response Time**: Fastest and slowest requests

### Understanding Response Times

- **< 200ms**: Excellent
- **200-500ms**: Good
- **500ms-1s**: Acceptable
- **> 1s**: May need optimization

### Failure Analysis

Check the "Failures" tab to see:
- Which requests failed
- Error messages
- Response codes
- Timestamps

## Best Practices

### 1. Start Small, Scale Gradually

- Begin with a small number of users (10-50)
- Gradually increase to find breaking points
- Monitor your application's resource usage

### 2. Test Realistic Scenarios

- Model user behavior accurately
- Use appropriate wait times between requests
- Test the most common user paths

### 3. Monitor Your Application

- Watch server CPU, memory, and network usage
- Monitor database performance
- Check application logs for errors

### 4. Test Different Load Patterns

- **Ramp-up**: Gradually increase users
- **Sustained load**: Constant number of users
- **Spike test**: Sudden increase in users
- **Stress test**: Find maximum capacity

### 5. Use Response Validation

Always validate responses to catch errors:

```python
with self.client.get("/endpoint", catch_response=True) as response:
    if response.status_code == 200:
        try:
            data = response.json()
            if data.get("status") == "ok":
                response.success()
            else:
                response.failure("Invalid response data")
        except:
            response.failure("Invalid JSON")
    else:
        response.failure(f"HTTP {response.status_code}")
```

### 6. Test in Staging First

- Never run load tests against production without approval
- Use staging environments that mirror production
- Coordinate with your team before large tests

### 7. Document Your Tests

- Document what each test scenario represents
- Keep notes on expected vs. actual results
- Track changes in performance over time

## Advanced Usage

### Running Distributed Tests

Run Locust in distributed mode across multiple machines:

**Master node:**
```bash
locust --master
```

**Worker nodes:**
```bash
locust --worker --master-host=<master-ip>
```

### Custom Test Data

Use test data files for dynamic content:

```python
import csv
import random

class UserBehavior(HttpUser):
    def on_start(self):
        # Load test data
        with open('test_data.csv', 'r') as f:
            self.test_data = list(csv.DictReader(f))
    
    @task
    def use_test_data(self):
        data = random.choice(self.test_data)
        self.client.get(f"/api/users/{data['id']}")
```

### Environment-Specific Configuration

Use environment variables or config files:

```python
import os

class UserBehavior(HttpUser):
    host = os.getenv("TARGET_HOST", "https://default-host.com")
```

### Custom Metrics

Add custom metrics using Locust's events:

```python
from locust import events

@events.request.add_listener
def on_request(request_type, name, response_time, response_length, exception, **kwargs):
    if exception:
        # Log or track custom metrics
        pass
```

## Troubleshooting

### Common Issues

1. **Connection Refused**: Check if the target host is correct and accessible
2. **SSL Errors**: Use `--insecure` flag for self-signed certificates
3. **Timeout Errors**: Increase timeout in `locustfile.py`:
   ```python
   self.client.timeout = 30
   ```
4. **Memory Issues**: Reduce number of users or use distributed mode

### Getting Help

- [Locust Documentation](https://docs.locust.io/)
- [Locust GitHub Issues](https://github.com/locustio/locust/issues)
- [Locust Community Forum](https://github.com/locustio/locust/discussions)

## License

This template is provided as-is for load testing purposes.
