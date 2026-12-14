import json

error_per_hour = {}
exception_count = {}
endpoint_times = {}

with open("log_file1.txt", "r") as file:
    for line in file:

        parts = line.split()

        # ---------- 1. Errors per hour + exception types ----------
        if len(parts) > 2 and parts[2] == "ERROR":
            #slicing and taking only the hour part of line in logs
            hour = line[0:13]
            #check if a particular hour's key exist in dictionary and increament its value by 1 if exists
            if hour in error_per_hour:
                error_per_hour[hour] += 1
            else:
                error_per_hour[hour] = 1

            for word in parts:
                word = word.rstrip(":,.")
                if word.endswith("Exception"):
                    name = word.split(".")[-1]
                    if name in exception_count:
                        exception_count[name] += 1
                    else:
                        exception_count[name] = 1

        # ---------- 2. Endpoint response times ----------
        if "completed in" in line:
            pos = parts.index("completed")
            method = parts[pos - 2]
            path = parts[pos - 1]

            # replace number IDs with {id} so /api/products/1042 and /2210 group together
            pieces = path.split("/")
            for i in range(len(pieces)):
                if pieces[i].isdigit():
                    pieces[i] = "{id}"
            path = "/".join(pieces)

            endpoint = method + " " + path
            time_ms = int(parts[-1].replace("ms", ""))

            if endpoint in endpoint_times:
                endpoint_times[endpoint].append(time_ms)
            else:
                endpoint_times[endpoint] = [time_ms]

# ---------- Print errors per hour ----------
print("Errors per hour:")
for key, value in error_per_hour.items():
    print(f"  {key}:00 {value} errors")

# ---------- Print top exceptions ----------
print("\nTop exceptions:")
top = sorted(exception_count.items(), key=lambda item: item[1], reverse=True)
for name, count in top[:5]:
    print(f"  {name}: {count}")

# ---------- Work out and print slowest endpoints ----------
endpoint_results = []
for endpoint, times in endpoint_times.items():
    endpoint_results.append({
        "endpoint": endpoint,
        "calls": len(times),
        "avg_ms": round(sum(times) / len(times)),
        "max_ms": max(times),
    })
endpoint_results = sorted(endpoint_results, key=lambda r: r["avg_ms"], reverse=True)

print("\nSlowest endpoints:")
for r in endpoint_results[:5]:
    print(f"  {r['endpoint']}: avg {r['avg_ms']}ms, max {r['max_ms']}ms, {r['calls']} calls")

# ---------- Save everything to a JSON report ----------
report = {
    "errors_per_hour": error_per_hour,
    "total_errors": sum(error_per_hour.values()),
    "top_exceptions": top[:5],
    "slowest_endpoints": endpoint_results[:5],
}
with open("report.json", "w") as f:
    json.dump(report, f, indent=2)

print("\nReport saved to report.json")