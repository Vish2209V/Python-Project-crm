class Customer:

    def __init__(self, customer_id, name, email, phone, total_spending=0):

       self.customer_id = customer_id

       self.name = name

       self.email = email

       self.phone = phone 

       self.total_spending = total_spending

    def __str__(self):

       return (f"Customer ID: {self.customer_id}\nName: {self.name}\nEmail: {self.email}\n"
               f"Phone: {self.phone}\nTotal Spending: ${self.total_spending:.2f}") 


class CRMSystem:

    def __init__(self) :

       self.customers = {} 

    def add_customer(self):

        customer_id = input("Enter customer ID: ")

        name = input("Enter customer name: ")

        phone = input("Enter customer phone number: ")

        total_spending = float(input("Enter total spending: $"))

        self.customers[customer_id] = Customer(customer_id, name, email, phone, total_spending)

        print("Customer added successfully")  


    def view_customer(self):

         customer_id = input("Enter customer ID to view details: ")

         if customer_id in self.customers:

            print(self.customers[customer_id])

         else:
            print("Customer not found.")


    def list_customers(self):

         if not self.customers:

            print("No customers found.")

         else:
             for customer in self.customers.values():

                 print(customer)
                 print("-" * 20)

    def top_spenders(self):

        if not self.customers:
            print("No customers found.")
        else:
            sorted_customers = sorted(self.customers.values(),key=lambda x: x.total_spending, reverse=True) 

            print("Top Spendors: ")

            for customer in sorted_customers[:5]:

                print(f"{customer.name} - ${customer.total_spending:.2f}") 

    def run(self):

         while True:

             print("\nCustomer Relationship Management System")
             print("1. Add Customer")
             print("2. View Customer")
             print("3. List All Customers")
             print("4. View Top Spenders")
             print("5. Exit")  

             choice = input("Enter your choice: ")

             if choice == "1":

                 self.add_customer()

             elif choice == "2":

                 self.view_customer() 

             elif choice == "3":

                 self.list_customer()

             elif choice == "4":

                 self.top_spenders()

             elif choice == "5":

                 print("Exiting the System.")
                 break

             else: 

                 print("Invalid choice. Please try again.")

if __name__ == "__main__":
    crm_system = CRMSystem()
    crm_system.run() 