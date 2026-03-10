# 👔 Employee Management System

A comprehensive command-line employee management system built with Python. This application helps HR departments and small businesses efficiently manage employee records with full CRUD operations, input validation, and persistent file storage.

## ✨ Features

- **Add Employees**: Register new employees with complete validation
- **View Records**: Display all employee records in a well-formatted table
- **Update Records**: Modify existing employee information
- **Delete Records**: Remove employees from the system
- **Input Validation**: Comprehensive validation for all user inputs including age range
- **Unique Employee IDs**: Automatic checking to prevent duplicate employee IDs
- **Persistent Storage**: All data stored in text file for persistence
- **User-Friendly Interface**: Clean CLI with emoji indicators and clear messages
- **Designation Management**: Pre-defined job roles for consistency

## 🚀 Getting Started

### Prerequisites

- Python 3.6 or higher

### Installation

1. Clone the repository:
```bash
git clone https://github.com/zain-cs/employee-management-system.git
cd employee-management-system
```

2. Run the program:
```bash
python employee_management.py
```

## 📖 Usage

When you run the program, you'll see an interactive menu:

```
=============================================
    EMPLOYEE MANAGEMENT SYSTEM
=============================================
1. Add Employee
2. View Employee Records
3. Update Employee Record
4. Delete Employee Record
5. Exit
---------------------------------------------
```

### Adding an Employee

Choose option 1 and provide the following information:
- **Employee Name**: Letters, spaces, and hyphens only
- **Age**: Numeric value between 18 and 100
- **Designation**: Choose from available positions
- **Employee ID**: Unique numeric identifier

**Example:**
```
Enter employee name: Ahmed Khan
Enter age of employee (18-100): 32
Enter designation: HR Manager
Enter employee ID: 1001
```

### Viewing Employees

Choose option 2 to display all employee records in a formatted table:

```
Name                      Age    Designation               Employee ID
---------------------------------------------------------------------------
Ahmed Khan                32     HR Manager                1001
Sara Ahmed                28     Administrative Officer    1002
Ali Hassan                35     Office Manager            1003
```

### Updating an Employee

Choose option 3, enter the employee ID, and provide updated information. All fields are validated before saving.

### Deleting an Employee

Choose option 4 and enter the employee ID of the employee you want to remove from the system.

## 🔧 Input Validation

The system includes comprehensive validation:

- ✅ **Names**: Only letters, spaces, and hyphens allowed
- ✅ **Age**: Must be between 18 and 100
- ✅ **Employee IDs**: Numeric values only, must be unique
- ✅ **Designations**: Must be from the pre-defined list
- ✅ **Menu Input**: Validates numeric choices between 1-5

## 💼 Available Designations

The system supports the following job positions:

- **Office Manager** - Oversees daily office operations
- **Administrative Officer** - Handles administrative tasks
- **HR Assistant** - Supports HR department activities
- **HR Manager** - Manages human resources operations
- **Clerk** - Performs clerical and data entry tasks

## 📁 Data Storage

All employee records are stored in `employees.txt` in the following format:
```
Name, Age, Designation, Employee ID
```

**Example:**
```
Ahmed Khan, 32, HR Manager, 1001
Sara Ahmed, 28, Administrative Officer, 1002
Ali Hassan, 35, Office Manager, 1003
```

## 🛠️ Technical Details

- **Language**: Python 3
- **Libraries Used**: 
  - `re` (Regular expressions for input validation)
- **File Handling**: Text file-based storage system
- **Architecture**: Modular function-based design with comprehensive error handling

## 🎯 Code Structure

```
employee_management.py
├── Configuration
│   ├── VALID_DESIGNATIONS   # List of accepted job positions
│   └── EMPLOYEE_FILE        # Data file path
├── Validation Functions
│   ├── is_valid_name()      # Validates employee names
│   ├── is_valid_age()       # Validates age (18-100)
│   ├── is_valid_designation() # Validates job positions
│   ├── is_valid_employee_id() # Validates employee IDs
│   └── is_employee_id_unique() # Checks for duplicate IDs
├── CRUD Operations
│   ├── add_employee()       # Adds new employee records
│   ├── view_employee()      # Displays all employees
│   ├── update_employee()    # Updates existing records
│   └── delete_employee()    # Deletes employee records
└── main()                   # Main program loop
```

## 💡 Key Features Explained

### Smart Validation
- All inputs are validated before processing
- Age restricted to working age range (18-100)
- Real-time feedback with emoji indicators (✅ ❌ ⚠️)
- Case-sensitive designation matching for data consistency

### Error Handling
- Handles missing files gracefully
- Validates data format and structure
- Provides clear error messages
- Transaction safety (changes only saved if validation passes)

### User Experience
- Clean, organized interface
- Consistent formatting with proper column alignment
- Helpful prompts and messages
- Safe exit option

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 Future Enhancements

- [ ] Add search functionality (by name, ID, designation)
- [ ] Implement salary management
- [ ] Add employee attendance tracking
- [ ] Generate payroll reports
- [ ] Export data to CSV/Excel
- [ ] Add employee photo management
- [ ] Implement leave management system
- [ ] Create GUI interface
- [ ] Add database storage (SQLite/MySQL)
- [ ] Implement user authentication for HR admin access
- [ ] Generate employee performance reports
- [ ] Add department management
- [ ] Email notifications for updates
- [ ] Multi-branch support for organizations

## 📊 Use Cases

This system is perfect for:
- **Small Businesses**: Managing 10-100 employees
- **Startups**: Simple HR record keeping
- **Learning Projects**: Understanding CRUD operations and file handling
- **HR Departments**: Basic employee information management
- **Office Administration**: Quick employee lookup and updates

## 🔒 Data Privacy

- All employee data is stored locally in a text file
- No external database or cloud storage
- Complete control over employee information
- Suitable for organizations with privacy requirements

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👤 Author

**Zain**
- GitHub: [@zain-cs](https://github.com/zain-cs)

## 🙏 Acknowledgments

- Thanks to the Python community for excellent documentation
- Inspired by the need for simple employee management solutions
- Built for learning and practical HR applications

## 📧 Support

For questions, suggestions, or issues:
- Open an issue on GitHub
- Contact via GitHub profile

---

⭐ **If you find this project useful, please consider giving it a star!**

💼 **Perfect for small businesses and learning Python file handling!**
