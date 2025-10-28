import csv
import matplotlib.pyplot as plt

log_file = "/tmp/urls/h1_urls_logx2.csv"

urls = []
latencies = []
dns_servers_count = []

with open(log_file, 'r') as f:
    reader = csv.DictReader(f)
    for i, row in enumerate(reader):
        if i >= 10:
            break
        urls.append(row['Domain'])
        latencies.append(float(row['Total_Resolution_Time']))
        if row['Response_or_Referral'].startswith("ERROR"):
            dns_servers_count.append(0)
        else:
            dns_servers_count.append(1)

                                 
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))

                 
ax1.bar(urls, latencies, color='skyblue')
ax1.set_ylabel("Total Resolution Time (s)")
ax1.set_title("DNS Resolution Latency for First 10 URLs (H1)")
ax1.set_xticklabels(urls, rotation=45, ha='right')

                             
ax2.bar(urls, dns_servers_count, color='orange')
ax2.set_ylabel("Number of DNS Servers Visited")
ax2.set_title("DNS Servers Visited per URL (First 10 URLs, H1)")
ax2.set_xticklabels(urls, rotation=45, ha='right')

plt.tight_layout()
plt.show()
