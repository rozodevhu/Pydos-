▒█▀▀█ ▒█░░▒█ ▒█▀▀▄ ▒█▀▀▀█ ▒█▀▀▀█ 
▒█▄▄█ ▒█▄▄▄█ ▒█░▒█ ▒█░░▒█ ░▀▀▀▄▄ 
▒█░░░ ░░▒█░░ ▒█▄▄▀ ▒█▄▄▄█ ▒█▄▄▄█

PyDOS is a lightweight, high-performance, asynchronous HTTP benchmarking tool written in pure Python. It uses built-in libraries to test web server performance under load without requiring any third-party dependencies.

---

## ⚡ Features

* **Zero Dependencies**: Runs on standard Python 3 packages (`asyncio`, `urllib`, `statistics`).
* **High Concurrency**: Uses an async semaphore to manage hundreds of simultaneous connections.
* **Detailed Latency Metrics**: Calculates average, P50, P95, P99, fastest, and slowest response times.
* **Error Tracking**: Aggregates and counts exception types if requests fail.
* **Bandwidth Analytics**: Tracks total data transferred, megabytes per second (MB/s), and megabits per second (Mbps).

---

## 🚀 Getting Started

### Prerequisites

* Python 3.7 or higher installed on your system.

### Configuration

Open the script in any text editor and modify the configuration variables at the top of the file:

```python
# The target web server to benchmark
URL = "http://your-target-server.com"

# Total number of HTTP requests to send during the test
TOTAL_REQUESTS = 10000

# Maximum number of concurrent requests allowed at one time
CONCURRENCY = 100
```

### Running the Tool

Execute the script from your terminal:

```bash
python pydos.py
```

---

## 📊 Output Metrics Explained

The script prints real-time completion updates and a detailed final report:

* **RESULTS**: Total requests sent, success/failure counts, total runtime, and Requests Per Second (RPS).
* **LATENCY**: Microsecond-accurate response distribution charts (P50, P95, P99).
* **STATUS CODES**: Breakdown and percentages of HTTP status codes returned by the server (e.g., 200, 404, 502).
* **ERRORS**: Aggregated log of system errors or network dropouts encountered during execution.
* **BANDWIDTH**: Total data consumed and data throughput rates.

---

## ⚠️ Legal & Ethical Disclaimer

This tool is designed strictly for **authorized performance testing, stress testing, and educational purposes**. Flooding a server with a high number of concurrent requests can disrupt web services. Do not use PyDOS against public infrastructure or servers you do not own or have explicit written permission to test.
