An Apache-style access log is available at `/app/access.log`. Each line records one
HTTP request: the client IP is the first whitespace-separated field, and the request
line (method, path, protocol) is the quoted string, e.g. `"GET /index.html HTTP/1.1"`.

Read the log and write a JSON summary to `/app/report.json`. The file must contain a
single JSON object with exactly these three keys:

- `total_requests` (integer): the number of request lines in the log.
- `unique_ips` (integer): the count of distinct client IP addresses.
- `top_path` (string): the request path that appears most often.

Success criteria:

1. A file exists at `/app/report.json` containing a single JSON object.
2. `total_requests` equals the total number of request lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` equals the most frequently requested path.
