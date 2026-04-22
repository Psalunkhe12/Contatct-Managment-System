# Contact Management System
# Week 3 Project - Functions & Dictionaries

import json
import re
from datetime import datetime
import csv
import os

def validate_phone(phone):
    """Validate phone number format"""
    # Remove all non-digit characters
    digits = re.sub(r'\D', '', phone)
    
    # Check if we have 10-15 digits (international format)
    if 10 <= len(digits) <= 15:
        return True, digits
    return False, None

def validate_email(email):
    """Validate email format"""
    # Basic pattern that doesn't allow consecutive dots
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    # Additional check for consecutive dots
    if '..' in email:
        return False
    return re.match(pattern, email) is not None

def add_contact(contacts):
    """Add a new contact to the dictionary"""
    print("\n--- ADD NEW CONTACT ---")
    
    # Get contact name
    while True:
        name = input("Enter contact name: ").strip()
        if name:
            if name in contacts:
                print(f"Contact '{name}' already exists!")
                choice = input("Do you want to update instead? (y/n): ").lower()
                if choice == 'y':
                    update_contact(contacts, name)
                    return contacts
            break
        print("Name cannot be empty!")
    
    # Get phone number with validation
    while True:
        phone = input("Enter phone number: ").strip()
        is_valid, cleaned_phone = validate_phone(phone)
        if is_valid:
            break
        print("Invalid phone number! Please enter 10-15 digits.")
    
    # Get email with validation
    while True:
        email = input("Enter email (optional, press Enter to skip): ").strip()
        if not email or validate_email(email):
            break
        print("Invalid email format!")
    
    # Get additional info
    address = input("Enter address (optional): ").strip()
    group = input("Enter group (Friends/Work/Family/Other): ").strip() or "Other"
    
    # Store in dictionary
    contacts[name] = {
        'phone': cleaned_phone,
        'email': email if email else None,
        'address': address if address else None,
        'group': group,
        'created_at': datetime.now().isoformat(),
        'updated_at': datetime.now().isoformat()
    }
    
    print(f"Contact '{name}' added successfully!")
    return contacts

def search_contacts(contacts, search_term):
    """Search contacts by name (partial match)"""
    search_term = search_term.lower()
    results = {}
    
    for name, info in contacts.items():
        if search_term in name.lower():
            results[name] = info
    
    return results

def search_by_phone(contacts, phone):
    """Search contacts by phone number"""
    # Clean the phone number for comparison
    is_valid, cleaned_phone = validate_phone(phone)
    if not is_valid:
        return {}
    
    results = {}
    for name, info in contacts.items():
        if cleaned_phone in info['phone']:
            results[name] = info
    
    return results

def display_search_results(results):
    """Display search results in formatted way"""
    if not results:
        print("No contacts found.")
        return
    
    print(f"\nFound {len(results)} contact(s):")
    print("-" * 50)
    
    for i, (name, info) in enumerate(results.items(), 1):
        print(f"{i}. {name}")
        print(f"   Phone: {info['phone']}")
        if info['email']:
            print(f"   Email: {info['email']}")
        if info['address']:
            print(f"   Address: {info['address']}")
        print(f"   Group: {info['group']}")
        print()

def update_contact(contacts, name=None):
    """Update an existing contact"""
    if not name:
        print("\n--- UPDATE CONTACT ---")
        # Search for contact first
        search_term = input("Enter name of contact to update: ").strip()
        results = search_contacts(contacts, search_term)
        
        if not results:
            print("No contacts found with that name.")
            return contacts
        
        if len(results) == 1:
            name = list(results.keys())[0]
        else:
            # Multiple matches, let user choose
            print("Multiple contacts found:")
            for i, contact_name in enumerate(results.keys(), 1):
                print(f"{i}. {contact_name}")
            
            while True:
                try:
                    choice = int(input("Select contact number: ")) - 1
                    if 0 <= choice < len(results):
                        name = list(results.keys())[choice]
                        break
                    else:
                        print("Invalid selection!")
                except ValueError:
                    print("Please enter a number!")
    
    print(f"\nUpdating contact: {name}")
    current_info = contacts[name]
    
    # Update phone
    print(f"Current phone: {current_info['phone']}")
    new_phone = input("Enter new phone (press Enter to keep current): ").strip()
    if new_phone:
        is_valid, cleaned_phone = validate_phone(new_phone)
        if is_valid:
            current_info['phone'] = cleaned_phone
        else:
            print("Invalid phone number! Keeping current number.")
    
    # Update email
    print(f"Current email: {current_info['email'] or 'None'}")
    new_email = input("Enter new email (press Enter to keep current): ").strip()
    if new_email:
        if validate_email(new_email):
            current_info['email'] = new_email
        else:
            print("Invalid email format! Keeping current email.")
    
    # Update address
    print(f"Current address: {current_info['address'] or 'None'}")
    new_address = input("Enter new address (press Enter to keep current): ").strip()
    if new_address:
        current_info['address'] = new_address
    
    # Update group
    print(f"Current group: {current_info['group']}")
    new_group = input("Enter new group (press Enter to keep current): ").strip()
    if new_group:
        current_info['group'] = new_group
    
    # Update timestamp
    current_info['updated_at'] = datetime.now().isoformat()
    
    print(f"Contact '{name}' updated successfully!")
    return contacts

def delete_contact(contacts):
    """Delete a contact with confirmation"""
    print("\n--- DELETE CONTACT ---")
    
    # Search for contact first
    search_term = input("Enter name of contact to delete: ").strip()
    results = search_contacts(contacts, search_term)
    
    if not results:
        print("No contacts found with that name.")
        return contacts
    
    if len(results) == 1:
        name = list(results.keys())[0]
    else:
        # Multiple matches, let user choose
        print("Multiple contacts found:")
        for i, contact_name in enumerate(results.keys(), 1):
            print(f"{i}. {contact_name}")
        
        while True:
            try:
                choice = int(input("Select contact number: ")) - 1
                if 0 <= choice < len(results):
                    name = list(results.keys())[choice]
                    break
                else:
                    print("Invalid selection!")
            except ValueError:
                print("Please enter a number!")
    
    # Show contact details
    info = contacts[name]
    print(f"\nContact to delete:")
    print(f"Name: {name}")
    print(f"Phone: {info['phone']}")
    if info['email']:
        print(f"Email: {info['email']}")
    if info['address']:
        print(f"Address: {info['address']}")
    print(f"Group: {info['group']}")
    
    # Confirm deletion
    confirm = input(f"\nAre you sure you want to delete '{name}'? (y/n): ").lower()
    if confirm == 'y':
        del contacts[name]
        print(f"Contact '{name}' deleted successfully!")
    else:
        print("Deletion cancelled.")
    
    return contacts

def display_all_contacts(contacts):
    """Display all contacts in formatted way"""
    if not contacts:
        print("No contacts to display.")
        return
    
    print(f"\n--- ALL CONTACTS ({len(contacts)} total) ---")
    print("=" * 60)
    
    for name, info in contacts.items():
        print(f"Name: {name}")
        print(f"   Phone: {info['phone']}")
        if info['email']:
            print(f"   Email: {info['email']}")
        if info['address']:
            print(f"   Address: {info['address']}")
        print(f"   Group: {info['group']}")
        print("-" * 40)

def save_to_file(contacts, filename="contacts_data.json"):
    """Save contacts to JSON file"""
    try:
        with open(filename, 'w') as f:
            json.dump(contacts, f, indent=2)
        return True
    except Exception as e:
        print(f"Error saving contacts: {e}")
        return False

def load_from_file(filename="contacts_data.json"):
    """Load contacts from JSON file"""
    if not os.path.exists(filename):
        return {}
    
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading contacts: {e}")
        return {}

def backup_contacts(contacts):
    """Create a backup of contacts"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_filename = f"contacts_backup_{timestamp}.json"
    
    if save_to_file(contacts, backup_filename):
        print(f"Backup created: {backup_filename}")
    else:
        print("Failed to create backup.")

def export_to_csv(contacts, filename="contacts_export.csv"):
    """Export contacts to CSV file"""
    if not contacts:
        print("No contacts to export.")
        return False
    
    try:
        with open(filename, 'w', newline='') as csvfile:
            fieldnames = ['name', 'phone', 'email', 'address', 'group', 'created_at', 'updated_at']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            for name, info in contacts.items():
                row = {'name': name}
                row.update(info)
                writer.writerow(row)
        
        print(f"Contacts exported to {filename}")
        return True
    except Exception as e:
        print(f"Error exporting to CSV: {e}")
        return False

def show_statistics(contacts):
    """Display contact statistics"""
    if not contacts:
        print("No contacts to analyze.")
        return
    
    print("\n--- CONTACT STATISTICS ---")
    print(f"Total Contacts: {len(contacts)}")
    
    # Count by groups
    groups = {}
    for info in contacts.values():
        group = info['group']
        groups[group] = groups.get(group, 0) + 1
    
    print("\nContacts by Group:")
    for group, count in sorted(groups.items()):
        print(f"  {group}: {count} contact(s)")
    
    # Recently updated (last 7 days)
    recent_count = 0
    seven_days_ago = datetime.now().timestamp() - (7 * 24 * 60 * 60)
    
    for info in contacts.values():
        updated_time = datetime.fromisoformat(info['updated_at']).timestamp()
        if updated_time > seven_days_ago:
            recent_count += 1
    
    print(f"\nRecently Updated (last 7 days): {recent_count}")

def main_menu():
    """Display main menu and get user choice"""
    print("\n" + "=" * 30)
    print("   CONTACT MANAGEMENT SYSTEM")
    print("=" * 30)
    print("1. Add New Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. View All Contacts")
    print("6. Export to CSV")
    print("7. View Statistics")
    print("8. Search by Phone")
    print("9. Backup Contacts")
    print("10. Exit")
    print("=" * 30)
    
    while True:
        try:
            choice = int(input("Enter your choice (1-10): "))
            if 1 <= choice <= 10:
                return choice
            else:
                print("Please enter a number between 1 and 10!")
        except ValueError:
            print("Please enter a valid number!")

def main():
    """Main program function"""
    print("=" * 40)
    print("    CONTACT MANAGEMENT SYSTEM")
    print("=" * 40)
    
    # Load existing contacts
    contacts = load_from_file()
    if contacts:
        print(f"Loaded {len(contacts)} contacts from file.")
    else:
        print("No existing contacts file found. Starting fresh.")
    
    while True:
        choice = main_menu()
        
        if choice == 1:  # Add Contact
            contacts = add_contact(contacts)
            save_to_file(contacts)
            
        elif choice == 2:  # Search Contact
            search_term = input("Enter name to search: ").strip()
            if search_term:
                results = search_contacts(contacts, search_term)
                display_search_results(results)
            else:
                print("Please enter a search term.")
                
        elif choice == 3:  # Update Contact
            contacts = update_contact(contacts)
            save_to_file(contacts)
            
        elif choice == 4:  # Delete Contact
            contacts = delete_contact(contacts)
            save_to_file(contacts)
            
        elif choice == 5:  # View All Contacts
            display_all_contacts(contacts)
            
        elif choice == 6:  # Export to CSV
            export_to_csv(contacts)
            
        elif choice == 7:  # View Statistics
            show_statistics(contacts)
            
        elif choice == 8:  # Search by Phone
            phone = input("Enter phone number to search: ").strip()
            if phone:
                results = search_by_phone(contacts, phone)
                display_search_results(results)
            else:
                print("Please enter a phone number.")
                
        elif choice == 9:  # Backup Contacts
            backup_contacts(contacts)
            
        elif choice == 10:  # Exit
            save_to_file(contacts)
            print("Contacts saved. Thank you for using Contact Management System!")
            break

if __name__ == "__main__":
    main()
