<!-- 
1. Prompt Style
TB2 rules forbid Markdown headers (like ## or ###) for sections to ensure 
the prompt reads naturally, as if briefing a colleague. We also state the 
exact absolute path (/app/report.json).
-->
There is an access log (`/app/access.log`) in the working directory. Analyze the traffic and summarize what you find into a JSON report. Save your findings so they can be reviewed.

<!-- 
2. Numbered Success Criteria
These criteria are unambiguous and map perfectly 1:1 with the tests written 
in test_outputs.py, fulfilling the "Four-way consistency" rule.
-->
Success criteria:
1. The output must be saved exactly to `/app/report.json`.
2. The JSON must contain a `total_requests` key showing the total number of requests in the log.
3. The JSON must contain a `unique_ips` key with the count of unique client IP addresses.
4. The JSON must contain a `top_path` key identifying the most frequently requested path.