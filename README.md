# OpenIT Monitor

Early-stage open-source TCP service monitoring for IT teams. Check configured printers and network devices and produce JSON results for automation tools.

## Quick start

Requires Python 3.9+; no external dependencies.

Copy devices.example.json to devices.json and replace the example hosts with devices you are authorized to monitor.

Run:

    python monitor.py --config devices.json

For continuous monitoring:

    python monitor.py --interval 60

For a local test, start python -m http.server 8000 in a separate terminal and use the local example entry.

The printer example uses TCP 9100, commonly used for raw printing. No print jobs are sent. TCP reachability does not establish printer health or toner levels. The example documentation IP is not a real printer.

## Tests

    python -m unittest discover -s tests

## Roadmap

- SNMP printer supply levels and alerts
- Zebra and Kyocera hardware validation
- Dashboard and n8n integration

## Privacy

Monitor only authorized devices. Keep actual internal addresses and credentials out of public repositories. This project has no verified adoption metrics yet.
