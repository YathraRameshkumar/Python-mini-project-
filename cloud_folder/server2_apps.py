"""
Server 2 - Cloud Ops & Monitoring.
"""

import data
import utils

_simulated_logs = [
    {"level": "INFO", "message": "Instance i-001 started", "resource": "vm:1"},
    {"level": "WARN", "message": "CPU usage above 70%", "resource": "vm:1"},
    {"level": "ERROR", "message": "Disk full on volume vol-002", "resource": "volume:2"},
    {"level": "INFO", "message": "Backup completed", "resource": "volume:1"},
    {"level": "INFO", "message": "Instance i-002 stopped", "resource": "vm:2"},
    {"level": "WARN", "message": "High memory on vm:1", "resource": "vm:1"},
    {"level": "INFO", "message": "Snapshot created", "resource": "volume:1"},
]
_alert_rules = []
_resource_tags = []


def _app_cost_breakdown():
    utils.print_header("Cost Breakdown")
    vms, vols = data.virtual_machines, data.storage_volumes
    compute_by_region = {}
    for vm in vms:
        r = vm["region"]
        if vm["state"] == "running":
            rate = {"small": 0.02, "medium": 0.05, "large": 0.10}.get(vm["size"], 0.02)
            compute_by_region[r] = compute_by_region.get(r, 0) + rate * 720
    storage_by_region = {}
    for v in vols:
        r = v["region"]
        storage_by_region[r] = storage_by_region.get(r, 0) + v["size_gb"] * 0.03
    print("  By region (compute approx 720 hrs, storage $0.03/GB):")
    all_regions = set(compute_by_region) | set(storage_by_region)
    for r in sorted(all_regions):
        c, s = compute_by_region.get(r, 0), storage_by_region.get(r, 0)
        print(f"    {r}: compute ${c:.2f}, storage ${s:.2f}")
    print(f"  Total: compute ${sum(compute_by_region.values()):.2f}, storage ${sum(storage_by_region.values()):.2f}")


def _app_log_viewer():
    utils.print_header("Log Viewer")
    print("Filter by level: 1=ALL, 2=INFO, 3=WARN, 4=ERROR. 0=Back")
    choice = utils.read_choice("Choice: ", ["0", "1", "2", "3", "4"])
    if choice == "0":
        return
    level_map = {"1": None, "2": "INFO", "3": "WARN", "4": "ERROR"}
    want = level_map[choice]
    for log in _simulated_logs:
        if want is None or log["level"] == want:
            print(f"  [{log['level']:5}] {log['resource']}: {log['message']}")


def _app_health_dashboard():
    utils.print_header("Health Dashboard")
    vms, vols = data.virtual_machines, data.storage_volumes
    print("  Virtual Machines:")
    for vm in vms or []:
        status = "healthy" if vm["state"] == "running" else "stopped"
        print(f"    ID {vm['id']} ({vm['name']}): {status}")
    if not vms:
        print("    (none)")
    print("  Storage Volumes:")
    for v in vols or []:
        print(f"    ID {v['id']} ({v['name']}): {v['size_gb']} GB - attached")
    if not vols:
        print("    (none)")
    print()


def _app_alerts_manager():
    global _alert_rules
    while True:
        utils.print_header("Alerts Manager")
        print("  1. Create alert rule")
        print("  2. List alert rules")
        print("  0. Back")
        choice = utils.read_choice("Choice: ", ["0", "1", "2"])
        if choice == "0":
            return
        if choice == "1":
            metric = utils.read_non_empty("Metric (e.g. CPU, Storage): ")
            condition = utils.read_non_empty("Condition (e.g. >, <): ")
            threshold = utils.read_non_empty("Threshold (e.g. 80, 100GB): ")
            _alert_rules.append({"metric": metric, "condition": condition, "threshold": threshold})
            print("Alert rule added.")
        elif choice == "2":
            if not _alert_rules:
                print("No alert rules.")
            else:
                for i, r in enumerate(_alert_rules, 1):
                    print(f"  {i}. {r['metric']} {r['condition']} {r['threshold']}")


def _app_tag_manager():
    global _resource_tags
    while True:
        utils.print_header("Tag Manager")
        print("  1. Add tag (resource type, ID, key, value)")
        print("  2. List all tags")
        print("  3. List tags for a resource")
        print("  0. Back")
        choice = utils.read_choice("Choice: ", ["0", "1", "2", "3"])
        if choice == "0":
            return
        if choice == "1":
            rtype = "vm" if utils.read_choice("Resource type (1=VM, 2=Volume): ", ["1", "2"]) == "1" else "volume"
            rid = utils.read_positive_int("Resource ID: ")
            key = utils.read_non_empty("Tag key (e.g. env): ")
            value = utils.read_non_empty("Tag value (e.g. prod): ")
            _resource_tags.append({"type": rtype, "id": rid, "key": key, "value": value})
            print("Tag added.")
        elif choice == "2":
            if not _resource_tags:
                print("No tags.")
            else:
                for t in _resource_tags:
                    print(f"  {t['type']}:{t['id']}  {t['key']}={t['value']}")
        elif choice == "3":
            rtype = "vm" if utils.read_choice("Resource type (1=VM, 2=Volume): ", ["1", "2"]) == "1" else "volume"
            rid = utils.read_positive_int("Resource ID: ")
            found = [t for t in _resource_tags if t["type"] == rtype and t["id"] == rid]
            if not found:
                print("No tags for this resource.")
            else:
                for t in found:
                    print(f"  {t['key']}={t['value']}")


def run_server2_menu():
    while True:
        utils.print_header("Server 2 — Cloud Ops & Monitoring")
        print("  1. Cost Breakdown (by region / type)")
        print("  2. Log Viewer (filter by level)")
        print("  3. Health Dashboard")
        print("  4. Alerts Manager")
        print("  5. Tag Manager")
        print("  0. Back to server selection")
        choice = utils.read_choice("Choice: ", ["0", "1", "2", "3", "4", "5"])
        if choice == "0":
            return
        if choice == "1":
            _app_cost_breakdown()
        elif choice == "2":
            _app_log_viewer()
        elif choice == "3":
            _app_health_dashboard()
        elif choice == "4":
            _app_alerts_manager()
        elif choice == "5":
            _app_tag_manager()
