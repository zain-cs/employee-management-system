import re

VALID_DESIGNATIONS = ['Office Manager', 'Administrative Officer', 'HR Assistant', 'HR Manager', 'Clerk']
EMPLOYEE_FILE = 'employees.txt'

def is_valid_name(name):
    return bool(name.strip() and re.match(r'^[A-Za-z\s-]+$', name))

def is_valid_age(age):
    if not age.strip() or not age.isdigit():
        return False
    age_num = int(age)
    return 18 <= age_num <= 100

def is_valid_designation(designation):
    return designation.strip() in VALID_DESIGNATIONS

def is_valid_employee_id(employee_id):
    return bool(employee_id.strip() and employee_id.isdigit())

def is_employee_id_unique(employee_id):
    try:
        with open(EMPLOYEE_FILE, "r") as file:
            for line in file:
                fields = line.strip().split(", ")
                if len(fields) >= 4 and fields[3] == employee_id:
                    return False
        return True
    except FileNotFoundError:
        return True

def add_employee():
    """Add a new employee record."""
    print("\n--- Add New Employee ---")
    
    name = input("Enter employee name (letters, spaces, or hyphens only): ").strip()
    if not is_valid_name(name):
        print("❌ Error: Invalid name. Use letters, spaces, or hyphens only.")
        return
    
    age = input("Enter age of employee (18-100): ").strip()
    if not is_valid_age(age):
        print("❌ Error: Invalid age. Age must be between 18 and 100.")
        return
    
    print(f"\nAvailable designations: {', '.join(VALID_DESIGNATIONS)}")
    designation = input("Enter designation: ").strip()
    if not is_valid_designation(designation):
        print(f"❌ Error: Invalid designation. Choose from: {', '.join(VALID_DESIGNATIONS)}")
        return
    
    employee_id = input("Enter employee ID (numeric only): ").strip()
    if not is_valid_employee_id(employee_id):
        print("❌ Error: Employee ID must be numeric only.")
        return
    
    if not is_employee_id_unique(employee_id):
        print("❌ Error: Employee ID already exists. Please use a unique ID.")
        return
    
    try:
        with open(EMPLOYEE_FILE, "a") as file:
            file.write(f"{name}, {age}, {designation}, {employee_id}\n")
        print("✅ Employee record added successfully!")
    except Exception as e:
        print(f"❌ Error saving record: {e}")

def view_employee():
    """Display all employee records."""
    print("\n--- Employee Records ---")
    
    try:
        with open(EMPLOYEE_FILE, "r") as file:
            lines = file.readlines()
            
        if not lines or all(not line.strip() for line in lines):
            print("No records found. Please add employees first.")
            return
        
        print(f"{'Name':<25} {'Age':<6} {'Designation':<25} {'Employee ID':<12}")
        print("-" * 75)
        
        for line in lines:
            if not line.strip():
                continue
            
            try:
                parts = line.strip().split(", ")
                if len(parts) != 4:
                    print(f"⚠️  Skipping invalid line: {line.strip()}")
                    continue
                
                name, age, designation, employee_id = parts
                print(f"{name:<25} {age:<6} {designation:<25} {employee_id:<12}")
            except ValueError as e:
                print(f"❌ Error processing line: {line.strip()} - {e}")
                
    except FileNotFoundError:
        print("No records found. Please add employees first.")

def update_employee():
    """Update an existing employee record."""
    print("\n--- Update Employee ---")
    
    target_employee_id = input("Enter employee ID to update: ").strip()
    updated = False
    
    try:
        with open(EMPLOYEE_FILE, "r") as file:
            lines = file.readlines()
        
        new_lines = []
        for line in lines:
            parts = line.strip().split(", ")
            
            if len(parts) != 4:
                new_lines.append(line)
                continue
            
            name, age, designation, employee_id = parts
            
            if employee_id == target_employee_id:
                print(f"\nCurrent record: {name}, Age: {age}, Designation: {designation}")
                print("Enter updated details:")
                
                new_name = input("Enter updated name: ").strip()
                if not is_valid_name(new_name):
                    print("❌ Error: Invalid name. Update cancelled.")
                    return
                
                new_age = input("Enter updated age (18-100): ").strip()
                if not is_valid_age(new_age):
                    print("❌ Error: Invalid age. Update cancelled.")
                    return
                
                print(f"\nAvailable designations: {', '.join(VALID_DESIGNATIONS)}")
                new_designation = input("Enter updated designation: ").strip()
                if not is_valid_designation(new_designation):
                    print("❌ Error: Invalid designation. Update cancelled.")
                    return
                
                new_line = f"{new_name}, {new_age}, {new_designation}, {employee_id}\n"
                new_lines.append(new_line)
                updated = True
            else:
                new_lines.append(line)
        
        if updated:
            with open(EMPLOYEE_FILE, "w") as file:
                file.writelines(new_lines)
            print("✅ Employee record updated successfully!")
        else:
            print("❌ Employee ID not found.")
            
    except FileNotFoundError:
        print("❌ No records found.")

def delete_employee():
    """Delete an employee record."""
    print("\n--- Delete Employee ---")
    
    target_employee_id = input("Enter employee ID to delete: ").strip()
    found = False
    
    try:
        with open(EMPLOYEE_FILE, "r") as file:
            lines = file.readlines()
        
        new_lines = []
        for line in lines:
            parts = line.strip().split(", ")
            
            if len(parts) == 4 and parts[3] == target_employee_id:
                found = True
                continue
            
            new_lines.append(line)
        
        if found:
            with open(EMPLOYEE_FILE, "w") as file:
                file.writelines(new_lines)
            print("✅ Employee record deleted successfully!")
        else:
            print("❌ No employee found with this ID.")
            
    except FileNotFoundError:
        print("❌ No records found.")

def main():
    """Main program loop."""
    while True:
        print("\n" + "=" * 45)
        print("    EMPLOYEE MANAGEMENT SYSTEM")
        print("=" * 45)
        print("1. Add Employee")
        print("2. View Employee Records")
        print("3. Update Employee Record")
        print("4. Delete Employee Record")
        print("5. Exit")
        print("-" * 45)
        
        try:
            ch = int(input("Enter your choice (1-5): "))
            
            if ch == 1:
                add_employee()
            elif ch == 2:
                view_employee()
            elif ch == 3:
                update_employee()
            elif ch == 4:
                delete_employee()
            elif ch == 5:
                print("\n👋 Thank you for using the Employee Management System!")
                break
            else:
                print("❌ Invalid choice. Please enter a number between 1 and 5.")
        
        except ValueError:
            print("❌ Invalid input. Please enter a number.")

if __name__ == "__main__":
    main()