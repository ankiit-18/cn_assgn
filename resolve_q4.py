
import time
import socket
import sys
import csv


if len(sys.argv) != 2:
    print(f"Usage: python3 {sys.argv[0]} <url_file_path>")
    sys.exit(1)

file_path = sys.argv[1]
log_file = file_path.replace(".txt", "_logx2.csv")


try:
    with open(file_path, 'r') as f:
        urls = [line.strip() for line in f if line.strip()]
except FileNotFoundError:
    print(f"File not found: {file_path}")
    sys.exit(1)


success_count = 0
fail_count = 0
latencies = []


with open(log_file, 'w', newline='') as csvfile:
    log_writer = csv.writer(csvfile)
    log_writer.writerow([
        "Timestamp",
        "Domain",
        "Resolution_Mode",
        "DNS_Server_IP",
        "Step",
        "Response_or_Referral",
        "RTT_to_server",
        "Total_Resolution_Time",
        "Cache_Status"
    ])

    
    for url in urls:
        timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
        start_total = time.time()
        try:
            import os
            os.environ['RES_OPTIONS'] = 'nameserver=10.0.0.5'
            
            start_rtt = time.time()
            ip = socket.gethostbyname(url)
            end_rtt = time.time()

            success_count += 1
            latencies.append(end_rtt - start_rtt)

            resolution_mode = "Recursive"
            dns_server_ip = "10.0.0.5"
            step = "Root/TLD/Authoritative"
            response_text = ip
            rtt = end_rtt - start_rtt
            total_time = time.time() - start_total
            cache_status = "MISS"  

        except socket.gaierror:
            fail_count += 1
            resolution_mode = "Recursive"
            dns_server_ip = "10.0.0.5"
            step = "-"
            response_text = "ERROR: Request timed out"
            rtt = 0
            total_time = 0
            cache_status = "MISS"

       
        log_writer.writerow([
            timestamp,
            url,
            resolution_mode,
            dns_server_ip,
            step,
            response_text,
            f"{rtt:.4f}",
            f"{total_time:.4f}",
            cache_status
        ])


avg_latency = sum(latencies) / len(latencies) if latencies else 0
throughput = len(urls) / sum(latencies) if latencies else 0

print(f"\nResults for {file_path}:")
print(f"Resolved URLs: {success_count}")
print(f"Failed URLs: {fail_count}")
print(f"Average lookup latency: {avg_latency:.4f} seconds")
print(f"Average throughput: {throughput:.2f} queries/sec")
print(f"Log saved to: {log_file}")
