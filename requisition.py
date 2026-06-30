# Requisition System
# Commit 2: Class, constructor, add requisition, approve requisition

class Requisition:

    requisition_counter = 10000
    all_requisitions = []

    def __init__(self, date, staff_id, staff_name):

        Requisition.requisition_counter = Requisition.requisition_counter + 1

        self.date = date
        self.staff_id = staff_id
        self.staff_name = staff_name
        self.requisition_id = Requisition.requisition_counter

        self.items = []
        self.total = 0
        self.status = "Pending"
        self.approval_reference = "Not available"

        Requisition.all_requisitions.append(self)

    def add_requisition(self, items):

        self.items = items
        self.total = 0

        for item in items:
            self.total = self.total + item["cost"]

        self.approve_requisition()

    def approve_requisition(self):

        if self.total < 500:
            self.status = "Approved"

            last_three = str(self.requisition_id)[-3:]
            self.approval_reference = self.staff_id + last_three

        else:
            self.status = "Pending"
            self.approval_reference = "Not available"