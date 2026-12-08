"""Check configured TCP services without scanning networks."""
import argparse
import concurrent.futures
import json
import socket
import time
from datetime import datetime, timezone


def check(device, timeout=3):
    start = time.monotonic()
    try:
        with socket.create_connection((device["host"], device["port"]), timeout):
            pass
        status = "reachable"
    except OSError:
        status = "unreachable"
    return {**device, "status": status,
            "elapsed_ms": round((time.monotonic() - start) * 1000),
            "checked_at": datetime.now(timezone.utc).isoformat()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default="devices.json")
    parser.add_argument("--timeout", type=float, default=3)
    parser.add_argument("--interval", type=float, default=0,
                        help="Seconds between checks; zero runs once")
    args = parser.parse_args()
    if args.timeout <= 0 or args.interval < 0:
        parser.error("Invalid timeout or interval")
    with open(args.config, encoding="utf-8") as file:
        devices = json.load(file)
    if not isinstance(devices, list) or not devices:
        parser.error("Config must contain a nonempty list of devices")
    for d in devices:
        if not isinstance(d, dict) or not isinstance(d.get("host"), str) or not d["host"] or type(d.get("port")) is not int or not 1 <= d["port"] <= 65535:
            parser.error("Each device requires a host and valid TCP port")
    try:
        while True:
            with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
                results = list(pool.map(lambda d: check(d, args.timeout), devices))
            print(json.dumps(results), flush=True)
            if not args.interval:
                break
            time.sleep(args.interval)
    except KeyboardInterrupt:
        return


if __name__ == "__main__":
    main()
