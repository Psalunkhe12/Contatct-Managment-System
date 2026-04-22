# Contact Management System

[![Python Version](https://img.shields.io/badge/python-3.6%2B-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-passing-brightgreen.svg)](test_contacts.py)
[![Code Style](https://img.shields.io/badge/code%20style-PEP%208-orange.svg)](https://www.python.org/dev/peps/pep-0008/)

> A comprehensive contact management system built with Python using dictionaries and functions. This system allows users to manage their contacts with full CRUD operations, search functionality, and data persistence.

## 🌟 Features

- ✅ **Add new contacts** with phone and email validation
- ✅ **Search contacts** by name (partial matching supported)
- ✅ **Update existing** contact information
- ✅ **Delete contacts** with confirmation
- ✅ **View all contacts** in formatted display
- ✅ **Export to CSV** format
- ✅ **Contact statistics** and analytics
- ✅ **Phone number search** functionality
- ✅ **Data persistence** with JSON storage
- ✅ **Backup system** with timestamped files
- ✅ **Input validation** for all fields
- ✅ **Error handling** for all operations
- ✅ **User-friendly** command-line interface

## 📋 Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Data Structure](#data-structure)
- [Features Overview](#features-overview)
- [Testing](#testing)
- [Output Examples](#output-examples)
- [Contributing](#contributing)
- [License](#license)

## 🚀 Installation

### Prerequisites
- Python 3.6 or higher
- No external dependencies required (uses standard library only)

### Setup
```bash
# Clone the repository
git clone https://github.com/yourusername/week3-contact-manager.git
cd week3-contact-manager

# (Optional) Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install requirements (if needed)
pip install -r requirements.txt
```

## 📖 Usage

### Running the Application
```bash
python contacts_manager.py
```

### Running Tests
```bash
python test_contacts.py
```

### Quick Start Guide
1. Run the application: `python contacts_manager.py`
2. Choose option 1 to add your first contact
3. Use option 2 to search for contacts
4. Explore other features through the menu

## 📁 Project Structure

```
week3-contact-manager/
├── contacts_manager.py      # Main application (435 lines)
├── test_contacts.py         # Comprehensive test suite
├── README.md               # This file
├── OUTPUT_EXAMPLES.md       # Detailed usage examples
├── PROJECT_REPORT.md       # Technical documentation
├── requirements.txt        # Dependencies
├── LICENSE                 # MIT License
├── CONTRIBUTING.md         # Contribution guidelines
├── .gitignore             # Git ignore rules
├── contacts_data.json     # Data storage (auto-generated)
├── contacts_export.csv    # CSV export (auto-generated)
└── contacts_backup_*.json # Backup files (auto-generated)
```

## 🏗️ Data Structure

The system uses a nested dictionary structure for optimal performance:

```python
contacts = {
    "John Doe": {
        "phone": "1234567890",
        "email": "john@example.com",
        "address": "123 Main St",
        "group": "Friends",
        "created_at": "2024-01-01T00:00:00",
        "updated_at": "2024-01-01T00:00:00"
    },
    "Jane Smith": {
        "phone": "9876543210",
        "email": "jane@example.com",
        "address": "456 Oak Ave",
        "group": "Work",
        "created_at": "2024-01-01T00:00:00",
        "updated_at": "2024-01-01T00:00:00"
    }
}
```

## 🎯 Features Overview

### Core Operations
- **Add Contacts**: Create new contacts with validation
- **Search**: Find contacts by name or phone number
- **Update**: Modify existing contact information
- **Delete**: Remove contacts with confirmation
- **Display**: View all contacts in formatted output

### Advanced Features
- **Data Export**: Export contacts to CSV format
- **Statistics**: View contact analytics by groups
- **Backup**: Create timestamped backup files
- **Persistence**: Automatic JSON storage

### Validation & Security
- **Phone Validation**: Supports international formats (10-15 digits)
- **Email Validation**: RFC-compliant email checking
- **Input Sanitization**: Clean and validate all user inputs
- **Error Handling**: Graceful error recovery

## 🧪 Testing

### Test Coverage
The project includes comprehensive tests covering:
- Phone number validation
- Email format validation
- Contact CRUD operations
- File save/load operations
- Search functionality
- Statistics generation

### Running Tests
```bash
python test_contacts.py
```

### Expected Output
```
==================================================
RUNNING CONTACT MANAGEMENT SYSTEM TESTS
==================================================
Testing phone validation... PASSED
Testing email validation... PASSED
Testing contact operations... PASSED
Testing file operations... PASSED
Testing statistics... PASSED

==================================================
ALL TESTS PASSED! 
==================================================
```

## 📊 Output Examples

For comprehensive output examples demonstrating all features, see **[OUTPUT_EXAMPLES.md](OUTPUT_EXAMPLES.md)** which includes:
- Complete user interaction examples
- Error handling demonstrations
- Search functionality output
- File operation examples
- Performance scenarios

### Sample Menu
```
===========================================
      CONTACT MANAGEMENT SYSTEM
===========================================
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
===========================================
```

### Sample Output
```
--- ADD NEW CONTACT ---
Enter contact name: John Doe
Enter phone number: +1 (234) 567-8900
Enter email (optional, press Enter to skip): john@example.com
Enter address (optional): 123 Main Street
Enter group (Friends/Work/Family/Other): Friends
Contact 'John Doe' added successfully!
```

## 🤝 Contributing

We welcome contributions! Please see our [**CONTRIBUTING.md**](CONTRIBUTING.md) for guidelines on:
- How to set up development environment
- Code style and testing requirements
- Pull request process
- Community guidelines

### Quick Contribution Steps
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## 📚 Documentation

- **[OUTPUT_EXAMPLES.md](OUTPUT_EXAMPLES.md)** - Comprehensive usage examples
- **[PROJECT_REPORT.md](PROJECT_REPORT.md)** - Technical project report
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - Contribution guidelines

## 🛠️ Technical Details

### Built With
- **Python 3.6+** - Core programming language
- **Standard Library Only** - No external dependencies
- **JSON** - Data persistence
- **CSV** - Export functionality
- **Regex** - Input validation

### Key Concepts Demonstrated
- **Functions**: Modular, reusable code design
- **Dictionaries**: Efficient key-value data storage
- **String Methods**: Advanced text manipulation
- **File Operations**: Data persistence and export
- **Input Validation**: Data quality assurance
- **Error Handling**: Robust error management

## 📈 Performance

- **Search Complexity**: O(n) where n = number of contacts
- **Memory Usage**: Efficient dictionary-based storage
- **File Operations**: Optimized JSON serialization
- **Scalability**: Tested with 100+ contacts

## 🐛 Troubleshooting

### Common Issues
1. **Permission Errors**: Ensure write access to project directory
2. **Python Version**: Requires Python 3.6 or higher
3. **File Corruption**: Backup files available for recovery

### Getting Help
- Check [OUTPUT_EXAMPLES.md](OUTPUT_EXAMPLES.md) for usage examples
- Review [PROJECT_REPORT.md](PROJECT_REPORT.md) for technical details
- Open an issue for bug reports or feature requests

## 📄 License

This project is licensed under the MIT License - see the [**LICENSE**](LICENSE) file for details.

## 🙏 Acknowledgments

- Built as part of Week 3 Python programming course
- Demonstrates mastery of functions and dictionaries
- Includes comprehensive testing and documentation

## 📞 Contact

For questions, suggestions, or issues:
- Create an issue on GitHub
- Check troubleshooting section
- Review documentation

---

**⭐ Star this repository if you find it helpful!**

**🔄 Fork and contribute to make it even better!**
