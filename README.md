

# Smart Log Analyzer (Python CLI)

A command-line tool built in Python to analyze Apache access logs efficiently.  
The tool parses raw log files, extracts structured request information, and generates useful analytics such as top request sources and HTTP status code distribution.

---

## Features

- Parses Apache access logs line-by-line (memory efficient)
- Extracts:
  - IP address
  - Timestamp
  - HTTP method
  - Requested endpoint
  - Status code
- Gracefully handles malformed log entries
- Computes:
  - Top-K most frequent IP addresses
  - HTTP status code distribution
- Configurable using command-line arguments

---

## Technologies & Concepts

- **Language:** Python
- **Libraries:** `re`, `argparse`, `heapq`, `collections`
- **Data Structures:**
  - `dict` / `defaultdict` for frequency counting
  - Min-Heap (`heapq`) for Top-K optimization
- **Concepts:**
  - Regex-based parsing
  - Streaming file processing
  - Defensive programming
  - Algorithmic optimization

---

## Project Structure

```

smart-log-analyzer/
│
├── log_analyzer.py
├── README.md
├── requirements.txt
└── resources/
└── access.log

````

---

## Usage

### Run the CLI tool

```
python app.py --file resources/access.log --top 5
````

### Arguments

* `--file` : Path to the access log file (required)
* `--top`  : Number of top IPs to display (default = 5)

Example:

```
python app.py --file /var/log/apache2/access.log --top 10
```

---

## Sample Output

```
Log File Summary
----------------
Total Lines   : 50000
Valid Lines   : 48732
Invalid Lines : 1268

Top 5 IPs:
1. 83.149.9.216  -> 132 requests
2. 192.168.1.1   -> 97 requests
3. 10.0.0.5      -> 88 requests
4. 172.16.0.2    -> 75 requests
5. 66.249.73.135 -> 63 requests

Status Code Summary:
200 -> 48231
404 -> 312
500 -> 18
```

---

## Time Complexity

* Log parsing: `O(n)`
* Frequency counting: `O(n)`
* Top-K IP extraction: `O(n log k)`
* Space complexity: `O(n)`

Where `n` is the number of log entries and `k` is the number of top IPs requested.

---

## Author
**Ishatva Singh Panwar**

