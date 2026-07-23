There is an Apache-style access log at `/app/access.log`. Parse it and write a JSON report to `/app/report.json`.

Success criteria:

1. The report is valid JSON and contains `total_requests`, the number of non-empty log entries in `/app/access.log`.
2. The report contains `unique_ips`, the number of distinct client IP addresses in the log.
3. The report contains `top_path`, the request path with the highest request count. If paths are tied, use the one that appears first among the tied paths in the log.
