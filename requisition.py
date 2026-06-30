# Requisition System
# Software Development Project


class Requisition:

    # requisition counter
    requisition_counter = 10000

    # Storing all requisitions
    all_requisitions = []

    # Constructor
    def __init__(self, date, staff_id, staff_name):

        Requisition.requisition_counter = Requisition.requisition_counter + 1

        # Storing details
        self.date = date
        self.staff_id = staff_id
        self.staff_name = staff_name
        self.requisition_id = Requisition.requisition_counter

        # Default values
        self.items = []
        self.total = 0
        self.status = "Pending"
        self.approval_reference = "Not available"

        # Saving requisition
        Requisition.all_requisitions.append(self)

    # Adding items
    def add_requisition(self, items):

        self.items = items
        self.total = 0

        # Calculating total cost
        for item in items:
            self.total = self.total + item["cost"]

        # Checking approval
        self.approve_requisition()

    # Approving automatically
    def approve_requisition(self):

        if self.total < 500:
            self.status = "Approved"

            # Create approval reference
            last_three = str(self.requisition_id)[-3:]
            self.approval_reference = self.staff_id + last_three

        else:
            self.status = "Pending"
            self.approval_reference = "Not available"

