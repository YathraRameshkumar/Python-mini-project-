"""
Server 1 - Cloud Compute & Resources.
"""

import data
import utils

_PRICE_PER_HOUR = {"small": 0.02, "medium": 0.05, "large": 0.10}
_STORAGE_PRICE_PER_GB = 0.03
_instance_schedules = []


def _app_cost_estimator():
    utils.print_header("Cloud Cost Estimator")
    print("  1. Instance cost (by size and hours)")
    print("  2. Storage cost (GB per month)")
    print("  0. Back")
    choice = utils.read_choice("Choice: ", ["0", "1", "2"])
    if choice == "0":
        return
    if choice == "1":
        print("Instance sizes: small, medium, large")
        size = input("Size: ").strip().lower() or "small"
        if size not in _PRICE_PER_HOUR:
            size = "small"
        hours_per_day = utils.read_positive_int("Hours per day (e.g. 24): ", default=24)
        days = utils.read_positive_int("Days per month (e.g. 30): ", default=30)
        total_hours = hours_per_day * days
        rate = _PRICE_PER_HOUR[size]
        cost = total_hours * rate
        print(f"  Estimated cost: ${cost:.2f} ({total_hours} hours × ${rate}/hr)")
    else:
        gb = utils.read_positive_int("Storage (GB): ", default=100)
        cost = gb * _STORAGE_PRICE_PER_GB
        print(f"  Estimated cost: ${cost:.2f}/month ({gb} GB × ${_STORAGE_PRICE_PER_GB}/GB)")


def _app_resource_usage():
    utils.print_header("Resource Usage Summary")
    vms, vols = data.virtual_machines, data.storage_volumes
    running = sum(1 for vm in vms if vm["state"] == "running")
    total_storage = sum(v["size_gb"] for v in vols)
    print(f"  Virtual Machines:  {len(vms)} total  ({running} running)")
    print(f"  Storage Volumes:   {len(vols)} total  ({total_storage} GB)")
    if vms:
        print("\n  By size:")
        for sz in ("small", "medium", "large"):
            n = sum(1 for vm in vms if vm["size"] == sz)
            if n:
                print(f"    {sz}: {n}")
    print()


def _app_region_status():
    utils.print_header("Region Status")
    regions = [("us-east-1", "Available"), ("us-west-2", "Available"), ("eu-west-1", "Available"), ("ap-south-1", "Degraded")]
    utils.print_table(["Region", "Status"], [(r, s) for r, s in regions])


def _app_instance_scheduler():
    global _instance_schedules
    while True:
        utils.print_header("Instance Scheduler")
        print("  1. Add schedule (VM ID, start time, stop time)")
        print("  2. List schedules")
        print("  0. Back")
        choice = utils.read_choice("Choice: ", ["0", "1", "2"])
        if choice == "0":
            return
        if choice == "1":
            if not data.virtual_machines:
                print("No VMs. Create VMs from Cloud Resources first.")
                continue
            vm_id = utils.read_positive_int("VM ID: ")
            start_t = utils.read_non_empty("Start time (e.g. 09:00): ")
            stop_t = utils.read_non_empty("Stop time (e.g. 18:00): ")
            _instance_schedules.append({"vm_id": vm_id, "start": start_t, "stop": stop_t})
            print("Schedule added.")
        elif choice == "2":
            if not _instance_schedules:
                print("No schedules.")
            else:
                for i, s in enumerate(_instance_schedules, 1):
                    print(f"  {i}. VM {s['vm_id']}: start {s['start']}, stop {s['stop']}")


def _app_capacity_planner():
    utils.print_header("Capacity Planner")
    users = utils.read_positive_int("Expected concurrent users: ", default=100)
    rps = utils.read_positive_int("Requests per second (approx): ", default=50)
    by_users = max(1, (users + 24) // 25)
    by_rps = max(1, (rps + 19) // 20)
    recommended = max(by_users, by_rps)
    print(f"  By users ({users}): suggest {by_users} instance(s)")
    print(f"  By requests ({rps}/s): suggest {by_rps} instance(s)")
    print(f"  Recommended: {recommended} instance(s) (small/medium)")


def run_server1_menu():
    while True:
        utils.print_header("Server 1 — Cloud Compute & Resources")
        print("  1. Cloud Cost Estimator")
        print("  2. Resource Usage Summary")
        print("  3. Region Status")
        print("  4. Instance Scheduler")
        print("  5. Capacity Planner")
        print("  0. Back to server selection")
        choice = utils.read_choice("Choice: ", ["0", "1", "2", "3", "4", "5"])
        if choice == "0":
            return
        if choice == "1":
            _app_cost_estimator()
        elif choice == "2":
            _app_resource_usage()
        elif choice == "3":
            _app_region_status()
        elif choice == "4":
            _app_instance_scheduler()
        elif choice == "5":
            _app_capacity_planner()
