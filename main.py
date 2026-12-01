

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from tempfile import NamedTemporaryFile


@dataclass
class Expense:
    title: str
    payer: str
    amount: int
    shares: dict


class SplitMate:
    def __init__(self, group_name, members=None):
        self.group_name = group_name
        self.members = []
        self.expenses = []
        for member in members or []:
            self.add_member(member)

    def add_member(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Enter a member name.")
        if name in self.members:
            raise ValueError("This member already belongs to the group.")
        self.members.append(name)

    @staticmethod
    def equal_shares(amount, participants):
        """Give any remaining won to participants in the supplied order."""
        participants = list(participants)
        if not participants or len(set(participants)) != len(participants):
            raise ValueError("Select at least one participant and select each only once.")
        if type(amount) is not int or amount <= 0:
            raise ValueError("The amount must be a positive whole number of won.")
        base, remainder = divmod(amount, len(participants))
        return {name: base + int(index < remainder)
                for index, name in enumerate(participants)}

    def add_equal_expense(self, title, payer, amount, participants=None):
        """Split among all group members or just the selected participants."""
        if participants is None:
            participants = self.members
        shares = self.equal_shares(amount, participants)
        self.add_custom_expense(title, payer, amount, shares)

    def add_custom_expense(self, title, payer, amount, shares):
        """Record the amount paid and each participant's agreed share."""
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Enter an expense title.")
        if payer not in self.members:
            raise ValueError("The payer must be a group member.")
        if type(amount) is not int or amount <= 0:
            raise ValueError("The amount must be a positive whole number of won.")
        if any(name not in self.members for name in shares):
            raise ValueError("Every participant must be a group member.")
        if any(type(value) is not int or value < 0 for value in shares.values()):
            raise ValueError("Each share must be a nonnegative whole number of won.")
        if sum(shares.values()) != amount:
            raise ValueError("The shares must add up to the expense amount.")
        self.expenses.append(Expense(title, payer, amount, dict(shares)))

    def calculate_balances(self):
        """Positive balances are owed money. Negative balances owe money."""
        balances = dict.fromkeys(self.members, 0)
        for expense in self.expenses:
            balances[expense.payer] += expense.amount
            for member, share in expense.shares.items():
                balances[member] -= share
        return balances

    def calculate_transfers(self):
        """Repeatedly match the largest remaining debt and credit."""
        balances = self.calculate_balances()
        transfers = []
        while any(balances.values()):
            sender = min(balances, key=balances.get)
            receiver = max(balances, key=balances.get)
            amount = min(-balances[sender], balances[receiver])
            transfers.append({"sender": sender, "receiver": receiver, "amount": amount})
            balances[sender] += amount
            balances[receiver] -= amount
        return transfers

    def save(self, filename):
        """Save the complete group, including all expenses, as JSON."""
        data = {"group_name": self.group_name, "members": self.members,
                "expenses": [asdict(expense) for expense in self.expenses]}
        path = Path(filename)
        with NamedTemporaryFile("w", encoding="utf-8", dir=path.parent,
                                delete=False) as file:
            temporary = Path(file.name)
        try:
            temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2),
                                 encoding="utf-8")
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)

    @classmethod
    def load(cls, filename):
        with open(filename, encoding="utf-8") as file:
            data = json.load(file)
        group = cls(data["group_name"], data["members"])
        for expense in data["expenses"]:
            group.add_custom_expense(**expense)
        return group
