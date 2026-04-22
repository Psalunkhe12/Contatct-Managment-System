# Contact Management System - Output Examples

This document contains comprehensive output examples demonstrating all features of the Contact Management System.

---

## 1. Application Startup

### First Run (No Existing Data)
```
========================================
    CONTACT MANAGEMENT SYSTEM
========================================
No existing contacts file found. Starting fresh.

==============================
   CONTACT MANAGEMENT SYSTEM
==============================
1. Add New Contact
2. Search Contact
3. Update Contact
4. Delete Contact
5. View All Contacts
6. Export to CSV
7. View Statistics
8. Search by Phone
9. Backup Contacts
10. Exit
==============================
Enter your choice (1-10):
```

### Subsequent Runs (Loading Existing Data)
```
========================================
    CONTACT MANAGEMENT SYSTEM
========================================
Loaded 3 contacts from file.

==============================
   CONTACT MANAGEMENT SYSTEM
==============================
1. Add New Contact
2. Search Contact
3. Update Contact
4. Delete Contact
5. View All Contacts
6. Export to CSV
7. View Statistics
8. Search by Phone
9. Backup Contacts
10. Exit
==============================
Enter your choice (1-10):
```

---

## 2. Adding Contacts

### Adding a Complete Contact
```
Enter your choice (1-10): 1

--- ADD NEW CONTACT ---
Enter contact name: John Doe
Enter phone number: +1 (234) 567-8900
Enter email (optional, press Enter to skip): john@example.com
Enter address (optional): 123 Main Street, New York, NY
Enter group (Friends/Work/Family/Other): Friends
Contact 'John Doe' added successfully!
```

### Adding a Minimal Contact
```
Enter your choice (1-10): 1

--- ADD NEW CONTACT ---
Enter contact name: Alice
Enter phone number: 555-123-4567
Enter email (optional, press Enter to skip): 
Enter address (optional): 
Enter group (Friends/Work/Family/Other): Work
Contact 'Alice' added successfully!
```

### Handling Duplicate Contact Names
```
Enter your choice (1-10): 1

--- ADD NEW CONTACT ---
Enter contact name: John Doe
Contact 'John Doe' already exists!
Do you want to update instead? (y/n): y

Updating contact: John Doe
Current phone: 12345678900
Enter new phone (press Enter to keep current): 0987654321
Current email: john@example.com
Enter new email (press Enter to keep current): john.doe@newemail.com
Current address: 123 Main Street, New York, NY
Enter new address (press Enter to keep current): 
Current group: Friends
Enter new group (press Enter to keep current): Work
Contact 'John Doe' updated successfully!
```

### Input Validation Examples
```
--- ADD NEW CONTACT ---
Enter contact name: 
Name cannot be empty!
Enter contact name: Test User
Enter phone number: 123
Invalid phone number! Please enter 10-15 digits.
Enter phone number: +1 (555) 123-4567
Enter email (optional, press Enter to skip): invalid-email
Invalid email format!
Enter email (optional, press Enter to skip): test@example.com
```

---

## 3. Search Functionality

### Search by Name (Exact Match)
```
Enter your choice (1-10): 2
Enter name to search: John Doe

Found 1 contact(s):
--------------------------------------------------
1. John Doe
   Phone: 12345678900
   Email: john.doe@newemail.com
   Address: 123 Main Street, New York, NY
   Group: Work
```

### Search by Name (Partial Match)
```
Enter your choice (1-10): 2
Enter name to search: john

Found 1 contact(s):
--------------------------------------------------
1. John Doe
   Phone: 12345678900
   Email: john.doe@newemail.com
   Address: 123 Main Street, New York, NY
   Group: Work
```

### Search with No Results
```
Enter your choice (1-10): 2
Enter name to search: xyz

No contacts found.
```

### Search by Phone Number
```
Enter your choice (1-10): 8
Enter phone number to search: 5551234567

Found 1 contact(s):
--------------------------------------------------
1. Alice
   Phone: 5551234567
   Group: Work
```

### Search with Multiple Results
```
Enter your choice (1-10): 2
Enter name to search: a

Found 2 contact(s):
--------------------------------------------------
1. Alice
   Phone: 5551234567
   Group: Work

2. Jane Anderson
   Phone: 9876543210
   Email: jane@company.com
   Address: 456 Oak Avenue
   Group: Friends
```

---

## 4. Update Contact

### Update Single Contact
```
Enter your choice (1-10): 3

--- UPDATE CONTACT ---
Enter name of contact to update: Alice

Updating contact: Alice
Current phone: 5551234567
Enter new phone (press Enter to keep current): 5559876543
Current email: None
Enter new email (press Enter to keep current): alice@workplace.com
Current address: None
Enter new address (press Enter to keep current): 789 Office Plaza
Current group: Work
Enter new group (press Enter to keep current): 
Contact 'Alice' updated successfully!
```

### Update with Multiple Matches
```
Enter your choice (1-10): 3

--- UPDATE CONTACT ---
Enter name of contact to update: a

Multiple contacts found:
1. Alice
2. Jane Anderson
Select contact number: 2

Updating contact: Jane Anderson
Current phone: 9876543210
Enter new phone (press Enter to keep current): 
Current email: jane@company.com
Enter new email (press Enter to keep current): jane.anderson@newcompany.com
Current address: 456 Oak Avenue
Enter new address (press Enter to keep current): 
Current group: Friends
Enter new group (press Enter to keep current): Family
Contact 'Jane Anderson' updated successfully!
```

---

## 5. Delete Contact

### Delete Single Contact
```
Enter your choice (1-10): 4

--- DELETE CONTACT ---
Enter name of contact to delete: Alice

Contact to delete:
Name: Alice
Phone: 5559876543
Email: alice@workplace.com
Address: 789 Office Plaza
Group: Work

Are you sure you want to delete 'Alice'? (y/n): y
Contact 'Alice' deleted successfully!
```

### Delete with Multiple Matches
```
Enter your choice (1-10): 4

--- DELETE CONTACT ---
Enter name of contact to delete: a

Multiple contacts found:
1. John Doe
2. Jane Anderson
Select contact number: 1

Contact to delete:
Name: John Doe
Phone: 12345678900
Email: john.doe@newemail.com
Address: 123 Main Street, New York, NY
   Group: Work

Are you sure you want to delete 'John Doe'? (y/n): n
Deletion cancelled.
```

### Delete with No Results
```
Enter your choice (1-10): 4

--- DELETE CONTACT ---
Enter name of contact to delete: nonexistent
No contacts found with that name.
```

---

## 6. View All Contacts

### Multiple Contacts Display
```
Enter your choice (1-10): 5

--- ALL CONTACTS (3 total) ---
============================================================
Name: John Doe
   Phone: 12345678900
   Email: john.doe@newemail.com
   Address: 123 Main Street, New York, NY
   Group: Work
----------------------------------------
Name: Jane Anderson
   Phone: 9876543210
   Email: jane.anderson@newcompany.com
   Address: 456 Oak Avenue
   Group: Family
----------------------------------------
Name: Bob Smith
   Phone: 5551112222
   Group: Other
----------------------------------------
```

### Empty Contacts List
```
Enter your choice (1-10): 5

No contacts to display.
```

---

## 7. Export to CSV

### Successful Export
```
Enter your choice (1-10): 6
Contacts exported to contacts_export.csv
```

### Export with No Contacts
```
Enter your choice (1-10): 6
No contacts to export.
```

### CSV File Content Example
```csv
name,phone,email,address,group,created_at,updated_at
John Doe,12345678900,john.doe@newemail.com,123 Main Street, New York, NY,Work,2024-01-01T12:00:00,2024-01-01T12:30:00
Jane Anderson,9876543210,jane.anderson@newcompany.com,456 Oak Avenue,Family,2024-01-01T11:00:00,2024-01-01T12:45:00
Bob Smith,5551112222,,,Other,2024-01-01T10:00:00,2024-01-01T10:00:00
```

---

## 8. View Statistics

### Statistics with Multiple Contacts
```
Enter your choice (1-10): 7

--- CONTACT STATISTICS ---
Total Contacts: 3

Contacts by Group:
  Family: 1 contact(s)
  Other: 1 contact(s)
  Work: 1 contact(s)

Recently Updated (last 7 days): 3
```

### Statistics with Single Contact
```
Enter your choice (1-10): 7

--- CONTACT STATISTICS ---
Total Contacts: 1

Contacts by Group:
  Friends: 1 contact(s)

Recently Updated (last 7 days): 1
```

### Statistics with No Contacts
```
Enter your choice (1-10): 7

No contacts to analyze.
```

---

## 9. Backup Contacts

### Successful Backup
```
Enter your choice (1-10): 9
Backup created: contacts_backup_20240122_143022.json
```

### Backup with No Contacts
```
Enter your choice (1-10): 9
Backup created: contacts_backup_20240122_143045.json
```

---

## 10. Exit Application

### Normal Exit
```
Enter your choice (1-10): 10
Contacts saved. Thank you for using Contact Management System!
```

---

## 11. Error Handling Examples

### Invalid Menu Choice
```
Enter your choice (1-10): 11
Please enter a number between 1 and 10!
Enter your choice (1-10): abc
Please enter a valid number!
Enter your choice (1-10): 5
```

### Invalid Selection in Multiple Choice
```
Multiple contacts found:
1. John Doe
2. Jane Anderson
Select contact number: 3
Invalid selection!
Select contact number: 0
Invalid selection!
Select contact number: abc
Please enter a number!
Select contact number: 1
```

---

## 12. File Operations Status

### Automatic Save After Operations
```
Contact 'John Doe' added successfully!
Contacts saved to contacts_data.json
```

### File Error Handling
```
Error saving contacts: [Errno 13] Permission denied
```

---

## 13. Advanced Features Demonstration

### Complex Search Scenarios
```
Enter name to search: smith

Found 1 contact(s):
--------------------------------------------------
1. Bob Smith
   Phone: 5551112222
   Group: Other
```

### Phone Number Format Variations
```
Enter phone number to search: (555) 111-2222

Found 1 contact(s):
--------------------------------------------------
1. Bob Smith
   Phone: 5551112222
   Group: Other
```

### Group-Based Organization
```
--- CONTACT STATISTICS ---
Total Contacts: 5

Contacts by Group:
  Family: 2 contact(s)
  Friends: 1 contact(s)
  Work: 1 contact(s)
  Other: 1 contact(s)

Recently Updated (last 7 days): 4
```

---

## 14. Data Persistence Examples

### JSON File Structure
```json
{
  "John Doe": {
    "phone": "12345678900",
    "email": "john.doe@newemail.com",
    "address": "123 Main Street, New York, NY",
    "group": "Work",
    "created_at": "2024-01-01T12:00:00",
    "updated_at": "2024-01-01T12:30:00"
  },
  "Jane Anderson": {
    "phone": "9876543210",
    "email": "jane.anderson@newcompany.com",
    "address": "456 Oak Avenue",
    "group": "Family",
    "created_at": "2024-01-01T11:00:00",
    "updated_at": "2024-01-01T12:45:00"
  }
}
```

### Backup File Naming
```
contacts_backup_20240122_143022.json
contacts_backup_20240122_151015.json
contacts_backup_20240122_163045.json
```

---

## 15. Performance Examples

### Large Dataset Handling
```
--- ALL CONTACTS (100 total) ---
============================================================
Name: User001
   Phone: 5550001001
   Email: user001@example.com
   Group: Work
----------------------------------------
Name: User002
   Phone: 5550001002
   Email: user002@example.com
   Group: Friends
----------------------------------------
...
[Continues for all 100 contacts]
```

### Search Performance
```
Enter name to search: user

Found 50 contact(s):
--------------------------------------------------
1. User001
   Phone: 5550001001
   Email: user001@example.com
   Group: Work
...
[Shows all 50 matching contacts]
```

---

These output examples demonstrate the complete functionality of the Contact Management System, including all user interactions, error handling, and edge cases. The system provides consistent, user-friendly output for all operations while maintaining data integrity and providing helpful feedback.
