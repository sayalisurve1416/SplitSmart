# SplitSmart – Smart Group Expense Divider

**Split expenses fairly, settle debts easily.**

SplitSmart is a Python-based console application designed to simplify group expense management. It helps friends, students and roommates record shared expenses, divide bills using different splitting methods, calculate individual balances and generate smart settlement suggestions.

## 🚀 Features

- **Group Management:** Create expense groups and add or view members.
- **Expense Management:** Add and delete expenses with unique expense IDs.
- **Equal Splitting:** Divide expenses equally among selected members.
- **Custom Splitting:** Assign specific amounts to individual members.
- **Percentage Splitting:** Divide expenses according to predefined percentages.
- **Personal Expenses:** Record expenses belonging to a specific member without sharing them with everyone.
- **Balance Calculation:** Automatically calculate how much each member owes or should receive.
- **Smart Settlement:** Generate payment suggestions to simplify debt settlement.
- **Expense History:** View previously recorded expenses.
- **Expense Reports:** Display total and category-wise spending.
- **JSON Storage:** Save expense data locally and load it when the application restarts.
- **Input Validation:** Handle invalid amounts, duplicate members and incorrect inputs.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| JSON | Data storage |
| Decimal | Accurate monetary calculations |
| Datetime | Expense date tracking |
| OS Module | File and directory handling |
| VS Code | Development environment |

## 📂 Project Structure

```text
SplitSmart/
│
├── main.py
├── storage.py
├── group.py
├── expense.py
├── splitting.py
├── balance.py
├── settlement.py
├── reports.py
│
├── data/
│   └── expenses.json
│
└── README.md
```

*Note: The `data` folder and `expenses.json` file are created automatically when the application initializes.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/SplitSmart.git
```

### 2. Navigate to the Project Folder

```bash
cd SplitSmart
```

### 3. Run the Application

```bash
python main.py
```

**Requirements:**
- Python 3.x
- Visual Studio Code (recommended)
- No external Python packages required.

## 📖 How to Use

1. Run the application using `python main.py`.
2. Create an expense group.
3. Add group members.
4. Add a new expense with its description, amount, category and payer.
5. Select an expense-splitting method:
   - Equal Split
   - Custom Split
   - Percentage Split
   - Personal Expense
6. View expense history and reports.
7. Calculate individual balances.
8. Generate smart settlement suggestions.
9. Delete an expense when required.
10. Exit the application. Expense data is saved locally in JSON format.

## 💡 Example

Consider three friends: A, B and C.

| Member | Amount Paid |
|---|---:|
| A | ₹600 |
| B | ₹200 |
| C | ₹100 |
| **Total** | **₹900** |

If the total expense is divided equally:

Each member's share = ₹900 / 3 = ₹300.

### Balance Summary

| Member | Paid | Share | Balance |
|---|---:|---:|---:|
| A | ₹600 | ₹300 | +₹300 |
| B | ₹200 | ₹300 | -₹100 |
| C | ₹100 | ₹300 | -₹200 |

### Smart Settlement

- B pays A ₹100.
- C pays A ₹200.

All group balances are settled.

## 🧪 Testing

The application can be tested using the following scenarios:

- Creating groups and adding members.
- Preventing duplicate member names.
- Adding valid and invalid expenses.
- Testing equal, custom and percentage splitting.
- Recording personal expenses.
- Calculating individual balances.
- Generating settlement suggestions.
- Adding and deleting expenses.
- Checking expense history and category-wise reports.
- Verifying JSON data persistence after restarting the application.

## 🎯 Project Objectives

- Simplify shared expense calculations.
- Reduce manual calculation errors.
- Maintain organised expense records.
- Provide flexible expense-splitting options.
- Make group debt settlement easier.
- Practise Python programming and modular development.

## 🔮 Future Enhancements

- Graphical user interface using Tkinter or Flask.
- User registration and authentication.
- PDF and Excel report generation.
- Cloud-based database integration.
- Online payment integration.
- Monthly expense analytics and visual dashboards.

## 👩‍💻 Author

**Sayali Surve**

B.Tech Information Technology Student

Interested in Python Development, Software Engineering and Technology.

## 📄 License

This project is developed for educational and academic purposes.
