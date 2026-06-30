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

    # Manager response
    def respond_requisition(self, response):

        if self.status == "Pending":

            if response.lower() == "approved":
                self.status = "Approved"

                # Create approval reference
                last_three = str(self.requisition_id)[-3:]
                self.approval_reference = self.staff_id + last_three

            elif response.lower() == "not approved":
                self.status = "Not approved"
                self.approval_reference = "Not available"

    # Displaying requisition
    def display_requisition(self):

        print("Date:", self.date)
        print("Requisition ID:", self.requisition_id)
        print("Staff ID:", self.staff_id)
        print("Staff Name:", self.staff_name)
        print("Total: $" + str(self.total))
        print("Status:", self.status)
        print("Approval Reference Number:", self.approval_reference)
        print()


# Displaying all requisitions
def display_all_requisitions():

    for req in Requisition.all_requisitions:
        req.display_requisition()


# Statistics
def requisition_statistics():

    total = len(Requisition.all_requisitions)

    approved = 0
    pending = 0
    not_approved = 0

    for req in Requisition.all_requisitions:

        if req.status == "Approved":
            approved = approved + 1

        elif req.status == "Pending":
            pending = pending + 1

        elif req.status == "Not approved":
            not_approved = not_approved + 1

    # Displaying statistics
    print("Displaying the Requisition Statistics")
    print("The total number of requisitions submitted:", total)
    print("The total number of approved requisitions:", approved)
    print("The total number of pending requisitions:", pending)
    print("The total number of not approved requisitions:", not_approved)
    print()


number = int(input("How many requisitions do you want to enter? "))

# Entering requisitions
for i in range(number):

    print()
    print("Enter Requisition", i + 1)

    # User details
    date = input("Enter Date: ")
    staff_id = input("Enter Staff ID: ")
    staff_name = input("Enter Staff Name: ")

    req = Requisition(date, staff_id, staff_name)

    items = []

    # Number of items
    item_number = int(input("How many items do you want to enter? "))

    # Enter item details
    for j in range(item_number):

        item_name = input("Enter Item Name: ")
        item_cost = float(input("Enter Item Cost: "))

        item = {
            "item": item_name,
            "cost": item_cost
        }

        items.append(item)

    # Adding items
    req.add_requisition(items)


# Results before manager response
print()
print("Before Manager Response")
display_all_requisitions()
requisition_statistics()

print()
print("Manager Response")

# Manager reviews pending requisitions
for req in Requisition.all_requisitions:

    if req.status == "Pending":

        print()
        print("Requisition ID:", req.requisition_id)
        print("Staff Name:", req.staff_name)
        print("Total: $" + str(req.total))
        print("Status:", req.status)

        response = input("Enter manager response approved / not approved / pending: ")

        if response.lower() == "approved":
            req.respond_requisition("approved")

        elif response.lower() == "not approved":
            req.respond_requisition("not approved")


# Showing final results
print()
print("After Manager Response")
display_all_requisitions()
requisition_statistics()