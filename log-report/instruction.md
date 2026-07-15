There is an Apache-style access log at `/app/access.log`. Each line has the form:

```
<client-ip> - - [<timestamp>] "<METHOD> <path> HTTP/1.1" <status> <bytes>
```

Parse the log and write a JSON summary report to `/app/report.json` with exactly
these three keys:

1. `total_requests` (integer) — the total number of log lines (requests) in the file.
2. `unique_ips` (integer) — the number of distinct client IP addresses (the first
   field on each line).
3. `top_path` (string) — the request path (the second token inside the quoted
   request, e.g. `/index.html`) that appears most often across all requests.

Example shape (values are illustrative only):

```json
{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}
```

Success criteria:

1. `/app/report.json` exists and contains valid JSON.
2. The JSON object has the keys `total_requests`, `unique_ips`, and `top_path`,
   with the types described above.
3. `total_requests` equals the number of requests in `/app/access.log`.
4. `unique_ips` equals the number of distinct client IPs in `/app/access.log`.
5. `top_path` equals the single most frequently requested path in
   `/app/access.log`.
