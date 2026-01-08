import re
from collections import defaultdict
import heapq
import argparse
from typing import DefaultDict
parser = argparse.ArgumentParser(description="Smart Log Analyzer")
parser.add_argument(
    "--file",
    type=str,
    required=True,
    help="Path to the access log file"
)

parser.add_argument(
    "--top",
    type=int,
    default=5,
    help="Number of top IPs to display"
)

args = parser.parse_args()

def parse_log_line(line:str) -> tuple | None:
    if not line:
        return None
    line = line.strip()
    ip = re.search(r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}",line).group()
    if not ip:
        return None
    timestamp = re.search(r"\[([^\]]+)\]",line).group(1)
    if not timestamp:
        return None
    request = re.search(r"\"([^\"]+)\"",line)
    if not request:
        return None
    method,endpoint,protocol = request.group(1).split()
    status = re.search(r"\"\s+(\d{3})\s",line).group(1)
    if not status:
        return None


    return (ip,timestamp,method,endpoint,status)
ip_freq = defaultdict(int)
status_freq = defaultdict(int)

count_ = 0
invalid_count = 0
file = open(args.file,'r')
for line in file:
    parsed = parse_log_line(line)
    count_ += 1
    if not parsed:
        invalid_count += 1
        continue
    ip = parsed[0]
    timestamp = parsed[1]
    method = parsed[2]
    endpoint = parsed[3]
    status = parsed[4]
    ip_freq[ip] += 1
    status_freq[status] += 1


k = args.top
maxheap = []
heapq.heapify(maxheap)
for ip,count in ip_freq.items():
    heapq.heappush(maxheap,(count,ip))
    if len(maxheap) > k:
        heapq.heappop(maxheap)

status_code = [(code,freq) for code,freq in status_freq.items()]
status_code.sort(key=lambda x:x[1],reverse=True)

print("#"*10)
print("\nLog File Summary\n")
print("#"*10)
print(f"\nValid Lines: {count_-invalid_count}")
print(f"Invalid Lines: {invalid_count}")
print(f"Total Lines: {count_}\n")
print("#"*10)
maxheap.sort(key=lambda x:x[0],reverse=True)
print(f"\nTop {k} ip's : \n ")
for (i,(freq,ip)) in enumerate(maxheap,start=1):
    print(f"{i}. {ip} --> {freq}")

print("\nStatus Code Summary\n")
for code,freq in status_code:
    print(f"{code} --> {freq}")
