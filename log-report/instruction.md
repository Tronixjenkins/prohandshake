# Task

An Apache access log is provided at:

```
/app/access.log
```

Your task is to analyze the log and generate a JSON report.

Write the report to:

```
/app/report.json
```

## Success Criteria

1. Create `/app/report.json` as a valid JSON object containing **exactly** these three keys:
   - `total_requests`
   - `unique_ips`
   - `top_path`

2. Set `total_requests` to the total number of non-empty log entries in `/app/access.log`.

3. Set `unique_ips` to the number of distinct client IP addresses found in the log.

4. Set `top_path` to the URL path that appears most frequently in the HTTP requests in the log.

## Expected Output Format

```json
{
  "total_requests": 123,
  "unique_ips": 15,
  "top_path": "/index.html"
}
```

