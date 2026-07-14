There's an Apache-style access log at `/app/access.log`. Each line is one HTTP request, for example:

```
192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024
```

Parse the log and write a JSON summary to `/app/report.json`. It must be a single JSON object with exactly these three keys:

- `total_requests` — integer: the number of non-empty request lines in the log.
- `unique_ips` — integer: how many distinct client IP addresses appear (the client IP is the first whitespace-separated field on each line).
- `top_path` — string: the request path (the target of the request, e.g. `/index.html`) that appears most often.

For example, a report might look like `{"total_requests": 42, "unique_ips": 7, "top_path": "/index.html"}` (values illustrative, not the answer).

Your work is done when:

1. `/app/report.json` exists and contains a single valid JSON object.
2. `total_requests` equals the number of non-empty lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` equals the most frequently requested path in the log.
