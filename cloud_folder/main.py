"""
Cloud Management Console - Mini project (functions and module`s only).
Flow: Login/Sign up (email + password) → IAM vs Root → Select Server 1 or 2 → Applications.
Run from project root: python main.py
"""

import os
import sys

# Ensure the folder containing main.py is on the path so utils, data, etc. are found
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import data
import utils
import auth
import vm_manager
import storage_manager
import server1_apps
import server2_apps

def show_dashboard():
    """Display overview of cloud resources."""
    utils.print_header("Dashboard")
    running = sum(1 for vm in data.virtual_machines if vm["state"] == "running")
    total_vms = len(data.virtual_machines)
    total_volumes = len(data.storage_volumes)
    total_storage_gb = sum(v["size_gb"] for v in data.storage_volumes)
    print(f" Virtual Machines: {total_vms} total ({running} running)")
    print(f" Storage Volumes: {total_volumes} total ({total_storage_gb} GB)")
    print()


def vm_menu():
    """Handle VM submenu."""
    while True:
        utils.print_header("Virtual Machines")
        print("  1. Create VM")
        print("  2. List VMs")
        print("  3. Start VM")
        print("  4. Stop VM")
        print("  5. Delete VM")
        print("  0. Back to main menu")
        choice = utils.read_choice("Choice: ", ["0", "1", "2", "3", "4", "5"])
        if choice == "0":
            return
        if choice == "1":
            vm_manager.create_vm()
        elif choice == "2":
            vm_manager.list_vms()
        elif choice == "3":
            vm_manager.start_vm()
        elif choice == "4":
            vm_manager.stop_vm()
        elif choice == "5":
            vm_manager.delete_vm()


def storage_menu():
    """Handle storage submenu."""
    while True:
        utils.print_header("Storage")
        print("  1. Create volume")
        print("  2. List volumes")
        print("  3. Delete volume")
        print("  0. Back to main menu")
        choice = utils.read_choice("Choice: ", ["0", "1", "2", "3"])
        if choice == "0":
            return
        if choice == "1":
            storage_manager.create_volume()
        elif choice == "2":
            storage_manager.list_volumes()
        elif choice == "3":
            storage_manager.delete_volume()


def cloud_resources_menu():
    """VM + Storage (for Root users)."""
    while True:
        show_dashboard()
        utils.print_header("Cloud Resources")
        print("  1. Virtual Machines")
        print("  2. Storage")
        print("  0. Back to server selection")
        choice = utils.read_choice("Choice: ", ["0", "1", "2"])
        if choice == "0":
            return
        if choice == "1":
            vm_menu()
        elif choice == "2":
            storage_menu()


def server_selection_menu():
    """Choose Server 1, Server 2, or (Root only) Cloud Resources."""
    while True:
        user = auth.get_current_user()
        if not user:
            return
        ut = user["user_type"].upper()
        utils.print_header(f"Select Server — {user['email']} ({ut} user)")
        print("  1. Server 1 — Cloud Compute & Resources")
        print("  2. Server 2 — Cloud Ops & Monitoring")
        if auth.is_root():
            print("  3. Cloud Resources (VMs & Storage)")
        print("  0. Logout")
        options = ["0", "1", "2"]
        if auth.is_root():
            options.append("3")
        choice = utils.read_choice("Choice: ", options)
        if choice == "0":
            auth.logout()
            print("Logged out.")
            return
        if choice == "1":
            server1_apps.run_server1_menu()
        elif choice == "2":
            server2_apps.run_server2_menu()
        elif choice == "3":
            cloud_resources_menu()
def main():
    """Entry point: login/signup → server selection → app menus."""
    print("\n  *** Cloud Management Console ***")
    while True:
        if not login_or_signup():
            print("\nGoodbye.")
            break
        server_selection_menu()


def login_or_signup():
    """Show login/signup screen; return True if user is logged in."""
    while True:
        utils.print_header("Cloud Management Console")
        print("  1. Login")
        print("  2. Sign up")
        print("  0. Exit")
        choice = utils.read_choice("Choice: ", ["0", "1", "2"])
        if choice == "0":
            return False
        if choice == "1":
            if auth.login():
                return True
        elif choice == "2":
            if auth.signup():
                return True
    return False




if __name__ == "__main__":
    main()

