import time
import socket
import sys

                                
if len(sys.argv) != 2:
    print("Usage: python3 resolve_metrics.py <url_file_path>")
    sys.exit(1)

file_path = sys.argv[1]

                         
try:
    with open(file_path, 'r') as f:
        urls = [line.strip() for line in f if line.strip()]
except FileNotFoundError:
    print(f"File not found: {file_path}")
    sys.exit(1)

success_count = 0
fail_count = 0
latencies = []

                  
for url in urls:
    try:
        start_time = time.time()
        ip = socket.gethostbyname(url)                  
        end_time = time.time()
        latencies.append(end_time - start_time)
        success_count += 1
    except socket.gaierror:
        fail_count += 1

                   
avg_latency = sum(latencies) / len(latencies) if latencies else 0
throughput = len(urls) / sum(latencies) if latencies else 0

               
print(f"\nResults for {file_path}:")
print(f"Resolved URLs: {success_count}")
print(f"Failed URLs: {fail_count}")
print(f"Average lookup latency: {avg_latency:.4f} seconds")
print(f"Average throughput: {throughput:.2f} queries/sec")
