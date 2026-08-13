import asyncio
import urllib.request
import time
import statistics
from collections import Counter

# ==========================================
# PYTHONISTA HTTP BENCHMARK
# No external packages required
# ==========================================
# ONLY CHANGE "TOTAL_REQUESTS" OR "CONCURRENCY"
URL = "http://Placeholder/"

TOTAL_REQUESTS = 10000
CONCURRENCY = 100

BANNER = r"""

▒█▀▀█ ▒█░░▒█ ▒█▀▀▄ ▒█▀▀▀█ ▒█▀▀▀█ 
▒█▄▄█ ▒█▄▄▄█ ▒█░▒█ ▒█░░▒█ ░▀▀▀▄▄ 
▒█░░░ ░░▒█░░ ▒█▄▄▀ ▒█▄▄▄█ ▒█▄▄▄█
"""


# ==========================================
# HTTP REQUEST
# ==========================================

def make_request():
    start = time.perf_counter()

    try:
        request = urllib.request.Request(
            URL,
            headers={
                "User-Agent": "Pythonista-Benchmark/1.0"
            }
        )

        with urllib.request.urlopen(
            request,
            timeout=TIMEOUT
        ) as response:

            body = response.read()

            elapsed = time.perf_counter() - start

            return {
                "ok": True,
                "status": response.status,
                "time": elapsed,
                "size": len(body),
                "error": None
            }

    except Exception as e:

        elapsed = time.perf_counter() - start

        return {
            "ok": False,
            "status": None,
            "time": elapsed,
            "size": 0,
            "error": type(e).__name__
        }


# ==========================================
# ASYNC WRAPPER
# ==========================================

async def async_request(semaphore):

    async with semaphore:

        loop = asyncio.get_running_loop()

        return await loop.run_in_executor(
            None,
            make_request
        )


# ==========================================
# PERCENTILE
# ==========================================

def percentile(values, percent):

    if not values:
        return 0

    values = sorted(values)

    index = int(
        len(values) * percent / 100
    )

    index = min(
        index,
        len(values) - 1
    )

    return values[index]


# ==========================================
# BENCHMARK
# ==========================================

async def benchmark():

    semaphore = asyncio.Semaphore(
        CONCURRENCY
    )

    start = time.perf_counter()

    tasks = [
        asyncio.create_task(
            async_request(semaphore)
        )
        for _ in range(TOTAL_REQUESTS)
    ]

    results = []

    completed = 0

    for task in asyncio.as_completed(tasks):

        result = await task

        results.append(result)

        completed += 1

        if completed % 25 == 0:
            print(
                f"Completed "
                f"{completed}/{TOTAL_REQUESTS}"
            )

    total_time = (
        time.perf_counter() - start
    )

    return results, total_time


# ==========================================
# MAIN
# ==========================================

def main():

    print(BANNER)
    print("=" * 50)
    print("PYTHONISTA HTTP BENCHMARK")
    print("=" * 50)

    print(f"URL:          {URL}")
    print(f"Requests:     {TOTAL_REQUESTS:,}")
    print(f"Concurrency:  {CONCURRENCY}")
    print()

    results, total_time = asyncio.run(
        benchmark()
    )

    successful = [
        r for r in results
        if r["ok"]
    ]

    failed = [
        r for r in results
        if not r["ok"]
    ]

    latencies = [
        r["time"]
        for r in successful
    ]

    statuses = Counter(
        r["status"]
        for r in successful
    )

    errors = Counter(
        r["error"]
        for r in failed
    )

    total_bytes = sum(
        r["size"]
        for r in results
    )

    # ======================================
    # RESULTS
    # ======================================

    rps = (
        len(results) / total_time
        if total_time > 0
        else 0
    )

    bytes_per_second = (
        total_bytes / total_time
        if total_time > 0
        else 0
    )

    mb_per_second = (
        bytes_per_second / 1024 / 1024
    )

    mbps = (
        bytes_per_second * 8 / 1_000_000
    )

    print()
    print("=" * 50)
    print("RESULTS")
    print("=" * 50)

    print(
        f"Total requests: {len(results):,}"
    )

    print(
        f"Successful:     {len(successful):,}"
    )

    print(
        f"Failed:         {len(failed):,}"
    )

    print(
        f"Total time:     {total_time:.3f}s"
    )

    print(
        f"RPS:            {rps:.2f}"
    )

    # ======================================
    # LATENCY
    # ======================================

    print()
    print("=" * 50)
    print("LATENCY")
    print("=" * 50)

    if latencies:

        print(
            f"Average:        "
            f"{statistics.mean(latencies) * 1000:.2f} ms"
        )

        print(
            f"P50:            "
            f"{percentile(latencies, 50) * 1000:.2f} ms"
        )

        print(
            f"P95:            "
            f"{percentile(latencies, 95) * 1000:.2f} ms"
        )

        print(
            f"P99:            "
            f"{percentile(latencies, 99) * 1000:.2f} ms"
        )

        print(
            f"Fastest:        "
            f"{min(latencies) * 1000:.2f} ms"
        )

        print(
            f"Slowest:        "
            f"{max(latencies) * 1000:.2f} ms"
        )

    # ======================================
    # STATUS CODES
    # ======================================

    print()
    print("=" * 50)
    print("STATUS CODES")
    print("=" * 50)

    if statuses:

        for status, count in sorted(
            statuses.items()
        ):

            percentage = (
                count / len(results) * 100
            )

            print(
                f"{status}: "
                f"{count:,} "
                f"({percentage:.2f}%)"
            )

    else:
        print("No HTTP responses.")

    # ======================================
    # ERRORS
    # ======================================

    print()
    print("=" * 50)
    print("ERRORS")
    print("=" * 50)

    if errors:

        for error, count in errors.most_common():

            print(
                f"{error}: {count:,}"
            )

    else:

        print("No errors.")

    # ======================================
    # BANDWIDTH
    # ======================================

    print()
    print("=" * 50)
    print("BANDWIDTH")
    print("=" * 50)

    print(
        f"Received:       "
        f"{total_bytes:,} bytes"
    )

    print(
        f"Received:       "
        f"{total_bytes / 1024 / 1024:.2f} MB"
    )

    print(
        f"Throughput:     "
        f"{mb_per_second:.2f} MB/s"
    )

    print(
        f"Throughput:     "
        f"{mbps:.2f} Mbps"
    )

    print("=" * 50)


# ==========================================
# RUN
# ==========================================

if __name__ == "__main__":
    main()
