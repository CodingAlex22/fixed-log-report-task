Read the Apache-style access log at /app/access.log and write a JSON report to /app/report.json. Do not modify /app/access.log.

The report must be a JSON object with exactly these three top-level keys: "total_requests", "unique_ips", and "top_path".

Count only valid access-log request lines. A valid request line has a client IP address as the first whitespace-separated field and a quoted HTTP request containing a method, a request path, and an HTTP version. Ignore malformed lines. Count each valid request line independently, including repeated identical requests.

"total_requests" must be the integer number of valid request lines.
"unique_ips" must be the integer number of distinct client IP addresses among valid request lines.
"top_path" must be the request path with the highest count among valid request lines. If multiple paths are tied for the highest count, use the lexicographically smallest tied path. If there are no valid request lines, use an empty string for "top_path".

Success criteria:
1. /app/report.json exists.
2. /app/report.json contains valid JSON.
3. The JSON object has exactly the keys "total_requests", "unique_ips", and "top_path".
4. "total_requests" equals the number of valid access-log request lines in /app/access.log.
5. "unique_ips" equals the number of distinct client IP addresses among valid request lines.
6. "top_path" is the most requested path, using lexicographic tie-breaking for ties.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
