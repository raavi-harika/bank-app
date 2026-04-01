from flask import Flask, request, jsonify

app = Flask(__name__)

# Fake database
accounts = [
    {"id": 1, "name": "Harika", "balance": 5000},
    {"id": 2, "name": "Ravi", "balance": 3000}
]

# Home
@app.route('/')
def home():
    return "🏦 Bank API Running!"

# Get all accounts
@app.route('/accounts', methods=['GET'])
def get_accounts():
    return jsonify(accounts)

# Get account by ID
@app.route('/accounts/<int:acc_id>', methods=['GET'])
def get_account(acc_id):
    for acc in accounts:
        if acc["id"] == acc_id:
            return jsonify(acc)
    return jsonify({"error": "Account not found"}), 404

# Create account
@app.route('/accounts', methods=['POST'])
def create_account():
    data = request.get_json()
    new_acc = {
        "id": len(accounts) + 1,
        "name": data["name"],
        "balance": data["balance"]
    }
    accounts.append(new_acc)
    return jsonify(new_acc), 201

# Deposit
@app.route('/deposit/<int:acc_id>', methods=['PUT'])
def deposit(acc_id):
    data = request.get_json()
    for acc in accounts:
        if acc["id"] == acc_id:
            acc["balance"] += data["amount"]
            return jsonify(acc)
    return jsonify({"error": "Account not found"}), 404

# Withdraw
@app.route('/withdraw/<int:acc_id>', methods=['PUT'])
def withdraw(acc_id):
    data = request.get_json()
    for acc in accounts:
        if acc["id"] == acc_id:
            if acc["balance"] >= data["amount"]:
                acc["balance"] -= data["amount"]
                return jsonify(acc)
            else:
                return jsonify({"error": "Insufficient balance"}), 400
    return jsonify({"error": "Account not found"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)