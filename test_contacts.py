# Test file for Contact Management System
# Week 3 Project - Functions & Dictionaries

import json
import os
from contacts_manager import (
    validate_phone, validate_email, add_contact, search_contacts,
    update_contact, delete_contact, save_to_file, load_from_file,
    export_to_csv, show_statistics, search_by_phone
)

def test_phone_validation():
    """Test phone number validation"""
    print("Testing phone validation...")
    
    # Valid phone numbers
    valid_phones = [
        "1234567890",
        "+1 (234) 567-8900",
        "555-123-4567",
        "+44 20 7946 0958"
    ]
    
    # Invalid phone numbers
    invalid_phones = [
        "123",
        "abc123",
        "",
        "12-34"
    ]
    
    for phone in valid_phones:
        is_valid, cleaned = validate_phone(phone)
        assert is_valid, f"Should be valid: {phone}"
        assert cleaned.isdigit(), f"Cleaned should be digits: {cleaned}"
    
    for phone in invalid_phones:
        is_valid, cleaned = validate_phone(phone)
        assert not is_valid, f"Should be invalid: {phone}"
    
    print("Phone validation tests passed!")

def test_email_validation():
    """Test email validation"""
    print("Testing email validation...")
    
    # Valid emails
    valid_emails = [
        "test@example.com",
        "user.name@domain.co.uk",
        "user+tag@example.org",
        "user123@test-domain.com"
    ]
    
    # Invalid emails
    invalid_emails = [
        "invalid-email",
        "@domain.com",
        "user@",
        "user..name@domain.com",
        ""
    ]
    
    for email in valid_emails:
        assert validate_email(email), f"Should be valid: {email}"
    
    for email in invalid_emails:
        assert not validate_email(email), f"Should be invalid: {email}"
    
    print("Email validation tests passed!")

def test_contact_operations():
    """Test contact CRUD operations"""
    print("Testing contact operations...")
    
    # Create test contacts
    contacts = {}
    
    # Test adding contacts
    contacts["John Doe"] = {
        'phone': '1234567890',
        'email': 'john@example.com',
        'address': '123 Main St',
        'group': 'Friends',
        'created_at': '2024-01-01T00:00:00',
        'updated_at': '2024-01-01T00:00:00'
    }
    
    contacts["Jane Smith"] = {
        'phone': '9876543210',
        'email': 'jane@example.com',
        'address': '456 Oak Ave',
        'group': 'Work',
        'created_at': '2024-01-01T00:00:00',
        'updated_at': '2024-01-01T00:00:00'
    }
    
    # Test search functionality
    results = search_contacts(contacts, "john")
    assert len(results) == 1
    assert "John Doe" in results
    
    results = search_contacts(contacts, "a")
    assert len(results) == 1  # Only Jane Smith contains 'a'
    
    # Test phone search
    results = search_by_phone(contacts, "1234567890")
    assert len(results) == 1
    assert "John Doe" in results
    
    print("Contact operations tests passed!")

def test_file_operations():
    """Test file save/load operations"""
    print("Testing file operations...")
    
    # Create test data
    test_contacts = {
        "Test User": {
            'phone': '1111111111',
            'email': 'test@example.com',
            'address': 'Test Address',
            'group': 'Test',
            'created_at': '2024-01-01T00:00:00',
            'updated_at': '2024-01-01T00:00:00'
        }
    }
    
    # Test save
    assert save_to_file(test_contacts, "test_contacts.json")
    
    # Test load
    loaded_contacts = load_from_file("test_contacts.json")
    assert loaded_contacts == test_contacts
    
    # Test CSV export
    assert export_to_csv(test_contacts, "test_contacts.csv")
    
    # Clean up test files
    if os.path.exists("test_contacts.json"):
        os.remove("test_contacts.json")
    if os.path.exists("test_contacts.csv"):
        os.remove("test_contacts.csv")
    
    print("File operations tests passed!")

def test_statistics():
    """Test statistics function"""
    print("Testing statistics...")
    
    # Create test data with different groups
    contacts = {
        "Friend1": {'phone': '1111111111', 'email': None, 'address': None, 'group': 'Friends', 'created_at': '2024-01-01T00:00:00', 'updated_at': '2024-01-01T00:00:00'},
        "Friend2": {'phone': '2222222222', 'email': None, 'address': None, 'group': 'Friends', 'created_at': '2024-01-01T00:00:00', 'updated_at': '2024-01-01T00:00:00'},
        "Work1": {'phone': '3333333333', 'email': None, 'address': None, 'group': 'Work', 'created_at': '2024-01-01T00:00:00', 'updated_at': '2024-01-01T00:00:00'},
        "Family1": {'phone': '4444444444', 'email': None, 'address': None, 'group': 'Family', 'created_at': '2024-01-01T00:00:00', 'updated_at': '2024-01-01T00:00:00'}
    }
    
    # Just test that the function runs without error
    show_statistics(contacts)
    
    print("Statistics tests passed!")

def run_all_tests():
    """Run all test functions"""
    print("=" * 50)
    print("RUNNING CONTACT MANAGEMENT SYSTEM TESTS")
    print("=" * 50)
    
    try:
        test_phone_validation()
        test_email_validation()
        test_contact_operations()
        test_file_operations()
        test_statistics()
        
        print("\n" + "=" * 50)
        print("ALL TESTS PASSED! ")
        print("=" * 50)
        
    except AssertionError as e:
        print(f"\nTEST FAILED: {e}")
    except Exception as e:
        print(f"\nERROR DURING TESTS: {e}")

if __name__ == "__main__":
    run_all_tests()
