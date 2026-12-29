# ACGN event tracker
Python 3.9+, Git, optional GitHub CLI. Empty initial database: import independently verified events before use.

## Initialize
```
git init -b main
git add .
git commit -m 'Initialize event tracker'
gh repo create acgn-event-tracker --private --source=. --remote=origin --push
```
Run gh auth login first. Do not put credentials in the repository.

## Update
Prepare a JSON array of patches with stable id, title, ip (array), type, city, venue, start_date, end_date, ticket_time (ISO 8601 +08:00 or null), status, official_url, ticket_url. Unknown fields use null. For a new event all required fields in store.py must be present. Existing events can be updated with partial patches. Verify source independently. Dispatch from an authenticated environment:
```
gh workflow run update.yml --ref main -f updates="$(cat updates.json)"
```
Check workflow success, then `git pull --ff-only`. This workflow is an ingestion endpoint, not a web crawler. A daily research agent must be separately connected to an authenticated execution environment to invoke it. No automatic ChatGPT-to-GitHub bridge is configured.

## Read
```
python3 scripts/store.py --upcoming --ip 绝区零
python3 scripts/api.py
curl http://127.0.0.1:8765/api/events/upcoming
```
API binds to localhost only; remote agents should use authenticated GitHub access. Do not expose the API publicly without authentication. For local daily sync schedule `git -C /absolute/path/acgn-event-tracker pull --ff-only` with your OS scheduler. Git history is the audit log. latest_updates.json is the last nonempty update, not necessarily today's update.
