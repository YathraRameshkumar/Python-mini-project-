"""
Cloud Console - Storage volume management.
"""

import data
import utils

REGIONS = ["us-east-1", "us-west-2", "eu-west-1", "ap-south-1"]


def create_volume():
    utils.print_header("Create Storage Volume")
    name = utils.read_non_empty("Volume name: ")
    size_gb = utils.read_positive_int("Size (GB): ", default=10)
    print("Regions: " + ", ".join(REGIONS))
    region = input("Region: ").strip() or REGIONS[0]
    if region not in REGIONS:
        region = REGIONS[0]
    vol_id = data.get_next_volume_id()
    vol = {"id": vol_id, "name": name, "size_gb": size_gb, "region": region}
    data.storage_volumes.append(vol)
    print(f"\nVolume created: ID={vol_id}, name={name}, size={size_gb} GB, region={region}")


def list_volumes():
    utils.print_header("Storage Volumes")
    if not data.storage_volumes:
        print("No volumes found.")
        return
    headers = ["ID", "Name", "Size (GB)", "Region"]
    rows = [(v["id"], v["name"], v["size_gb"], v["region"]) for v in data.storage_volumes]
    utils.print_table(headers, rows)


def _find_volume_by_id(vol_id):
    for v in data.storage_volumes:
        if v["id"] == vol_id:
            return v
    return None


def delete_volume():
    utils.print_header("Delete Storage Volume")
    list_volumes()
    if not data.storage_volumes:
        return
    vol_id = utils.read_positive_int("Volume ID to delete: ")
    vol = _find_volume_by_id(vol_id)
    if not vol:
        print("Volume not found.")
        return
    data.storage_volumes.remove(vol)
    print(f"Volume '{vol['name']}' (ID={vol_id}) deleted.")
