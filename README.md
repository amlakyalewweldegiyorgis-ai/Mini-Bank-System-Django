# 🏦 Mini Bank System - Django

A robust, enterprise-grade banking transaction engine built with Python and Django. This system implements secure asset adjustments using strict ACID principles to ensure data consistency during banking operations.

## ✨ Key Features
* **Secure Deposits:** Validates incoming assets against negative values.
* **Concurrent Withdrawals:** Uses database row-locking (`select_for_update`) inside atomic transactions to eliminate race conditions.
* **Inter-Account Transfers:** Safely manages dual-account updates, ensuring both balances shift successfully or roll back completely on failure.

## 🛠️ System Architecture
The banking operations are controlled strictly through specialized class methods inside the `Transaction` model:
* `Transaction.make_deposit(account, amount)`
* `Transaction.make_withdraw(account, amount)`
* `Transaction.make_transfer(sender_account, receiver_account, amount)`

---

## 🚀 Local Installation & Setup

Follow these steps to run the Mini Bank System locally on your machine:

### 1. Prerequisites
Ensure you have **Python 3.13** and **Pipenv** installed on your system.


### 2. Clone the Repository
```bash
git clone [https://github.com/amlakyalewweldegiyorgis-ai/Mini-Bank-System-Django.git](https://github.com/amlakyalewweldegiyorgis-ai/Mini-Bank-System-Django.git)
cd Mini-Bank-System-Django