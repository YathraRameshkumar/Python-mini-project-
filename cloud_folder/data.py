"""
Cloud Console - In-memory data store for VMs, storage, and users.
"""

users = []
current_user = None
virtual_machines = []
storage_volumes = []
_next_vm_id = 1
_next_volume_id = 1


def get_next_vm_id():
    global _next_vm_id
    vid = _next_vm_id
    _next_vm_id += 1
    return vid


def get_next_volume_id():
    global _next_volume_id
    vid = _next_volume_id
    _next_volume_id += 1
    return vid


def reset_data():
    global users, current_user, virtual_machines, storage_volumes, _next_vm_id, _next_volume_id
    users = []
    current_user = None
    virtual_machines = []
    storage_volumes = []
    _next_vm_id = 1
    _next_volume_id = 1
