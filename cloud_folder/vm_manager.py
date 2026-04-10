"""
Cloud Console - Virtual Machine management.
"""

import data
import utils

VM_SIZES = ["small", "medium", "large"]
REGIONS = ["us-east-1", "us-west-2", "eu-west-1", "ap-south-1"]


def create_vm():
    utils.print_header("Create Virtual Machine")
    name = utils.read_non_empty("VM name: ")
    print("Sizes: small, medium, large")
    size = utils.read_non_empty("Size: ").lower()
    if size not in VM_SIZES:
        size = "small"
    print("Regions: " + ", ".join(REGIONS))
    region = utils.read_non_empty("Region: ").strip()
    if region not in REGIONS:
        region = REGIONS[0]
    vm_id = data.get_next_vm_id()
    vm = {"id": vm_id, "name": name, "size": size, "region": region, "state": "stopped"}
    data.virtual_machines.append(vm)
    print(f"\nVM created: ID={vm_id}, name={name}, size={size}, region={region}")


def list_vms():
    utils.print_header("Virtual Machines")
    if not data.virtual_machines:
        print("No VMs found.")
        return
    headers = ["ID", "Name", "Size", "Region", "State"]
    rows = [(vm["id"], vm["name"], vm["size"], vm["region"], vm["state"]) for vm in data.virtual_machines]
    utils.print_table(headers, rows)


def _find_vm_by_id(vm_id):
    for vm in data.virtual_machines:
        if vm["id"] == vm_id:
            return vm
    return None


def delete_vm():
    utils.print_header("Delete Virtual Machine")
    list_vms()
    if not data.virtual_machines:
        return
    vm_id = utils.read_positive_int("VM ID to delete: ")
    vm = _find_vm_by_id(vm_id)
    if not vm:
        print("VM not found.")
        return
    data.virtual_machines.remove(vm)
    print(f"VM '{vm['name']}' (ID={vm_id}) deleted.")


def start_vm():
    utils.print_header("Start Virtual Machine")
    list_vms()
    if not data.virtual_machines:
        return
    vm_id = utils.read_positive_int("VM ID to start: ")
    vm = _find_vm_by_id(vm_id)
    if not vm:
        print("VM not found.")
        return
    if vm["state"] == "running":
        print("VM is already running.")
        return
    vm["state"] = "running"
    print(f"VM '{vm['name']}' (ID={vm_id}) started.")


def stop_vm():
    utils.print_header("Stop Virtual Machine")
    list_vms()
    if not data.virtual_machines:
        return
    vm_id = utils.read_positive_int("VM ID to stop: ")
    vm = _find_vm_by_id(vm_id)
    if not vm:
        print("VM not found.")
        return
    if vm["state"] == "stopped":
        print("VM is already stopped.")
        return
    vm["state"] = "stopped"
    print(f"VM '{vm['name']}' (ID={vm_id}) stopped.")
