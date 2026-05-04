# Module 8 Assignment: Data Lookup with Dictionaries & Basic Aggregation
# GlobalTech Solutions Customer Management System
#Mateus Santos


# Welcome message
print("=" * 60)
print("GLOBALTECH SOLUTIONS - CUSTOMER MANAGEMENT SYSTEM")
print("=" * 60)

# TODO 1: Create a dictionary of service categories and hourly rates
services = {
    "Web Development": 150,
    "Data Analysis": 175,
    "Cybersecurity": 220,
    "Cloud Consulting": 200,
    "Technical Support": 95
}

# TODO 2: Create customer dictionaries
customer1 = {
    "company_name": "Sunrise Retail Group",
    "contact_person": "Olivia Carter",
    "email": "olivia@sunriseretail.com",
    "phone": "813-555-1010"
}

customer2 = {
    "company_name": "BlueWave Logistics",
    "contact_person": "Daniel Perez",
    "email": "daniel@bluewavelogistics.com",
    "phone": "813-555-2020"
}

customer3 = {
    "company_name": "Peak Health Systems",
    "contact_person": "Sophia Nguyen",
    "email": "sophia@peakhealth.com",
    "phone": "813-555-3030"
}

customer4 = {
    "company_name": "Metro Finance Partners",
    "contact_person": "James Wilson",
    "email": "james@metrofinance.com",
    "phone": "813-555-4040"
}

# TODO 3: Create a master customers dictionary
customers = {
    "C001": customer1,
    "C002": customer2,
    "C003": customer3,
    "C004": customer4
}

# TODO 4: Display all customers
print("\nAll Customers:")
print("-" * 60)
for customer_id, customer_info in customers.items():
    print(f"{customer_id}:")
    for key, value in customer_info.items():
        print(f"  {key}: {value}")
    print()

# TODO 5: Look up specific customers
c002_info = customers["C002"]
c003_contact = customers["C003"]["contact_person"]
c999_info = customers.get("C999", "Customer C999 not found")

print("\n\nCustomer Lookups:")
print("-" * 60)
print("C002 Info:", c002_info)
print("C003 Contact Person:", c003_contact)
print("C999 Info:", c999_info)

# TODO 6: Update customer information
customers["C001"]["phone"] = "813-555-1111"
customers["C002"]["industry"] = "Transportation"

print("\n\nUpdating Customer Information:")
print("-" * 60)
print("Updated C001:", customers["C001"])
print("Updated C002:", customers["C002"])

# TODO 7: Create project dictionaries for each customer
project1 = {
    "name": "E-Commerce Website Upgrade",
    "service": "Web Development",
    "hours": 120,
    "budget": 18000
}

project2 = {
    "name": "Sales Dashboard Setup",
    "service": "Data Analysis",
    "hours": 80,
    "budget": 14000
}

project3 = {
    "name": "Network Security Audit",
    "service": "Cybersecurity",
    "hours": 60,
    "budget": 13500
}

project4 = {
    "name": "Cloud Migration",
    "service": "Cloud Consulting",
    "hours": 90,
    "budget": 20000
}

project5 = {
    "name": "Help Desk Support Plan",
    "service": "Technical Support",
    "hours": 50,
    "budget": 5000
}

project6 = {
    "name": "Data Reporting Automation",
    "service": "Data Analysis",
    "hours": 70,
    "budget": 12250
}

projects = {
    "C001": [project1, project2],
    "C002": [project3],
    "C003": [project4, project5],
    "C004": [project6]
}

print("\n\nProject Information:")
print("-" * 60)
for customer_id, customer_projects in projects.items():
    print(f"{customer_id}:")
    for project in customer_projects:
        print(f"  {project}")
    print()

# TODO 8: Calculate project costs
print("\n\nProject Cost Calculations:")
print("-" * 60)
for customer_id, customer_projects in projects.items():
    for project in customer_projects:
        hourly_rate = services[project["service"]]
        cost = hourly_rate * project["hours"]
        print(f"{customer_id} - {project['name']}")
        print(f"  Service: {project['service']}")
        print(f"  Hours: {project['hours']}")
        print(f"  Hourly Rate: ${hourly_rate}")
        print(f"  Calculated Cost: ${cost}")
        print()

# TODO 9: Customer statistics using dictionary methods
customer_ids = list(customers.keys())
customer_companies = [customer["company_name"] for customer in customers.values()]
total_customers = len(customers)

print("\n\nCustomer Statistics:")
print("-" * 60)
print("Customer IDs:", customer_ids)
print("Customer Companies:", customer_companies)
print("Total Customers:", total_customers)

# TODO 10: Service usage analysis
service_counts = {}
for customer_projects in projects.values():
    for project in customer_projects:
        service_name = project["service"]
        service_counts[service_name] = service_counts.get(service_name, 0) + 1

print("\n\nService Usage Analysis:")
print("-" * 60)
for service, count in service_counts.items():
    print(f"{service}: {count}")

# TODO 11: Financial aggregations
all_projects = []
for customer_projects in projects.values():
    for project in customer_projects:
        all_projects.append(project)

total_hours = sum(project["hours"] for project in all_projects)
total_budget = sum(project["budget"] for project in all_projects)
avg_budget = total_budget / len(all_projects)
max_budget = max(project["budget"] for project in all_projects)
min_budget = min(project["budget"] for project in all_projects)

most_expensive_project = max(all_projects, key=lambda project: project["budget"])
least_expensive_project = min(all_projects, key=lambda project: project["budget"])

print("\n\nFinancial Summary:")
print("-" * 60)
print("Total Hours:", total_hours)
print("Total Budget:", total_budget)
print("Average Project Budget:", avg_budget)
print("Max Budget:", max_budget)
print("Min Budget:", min_budget)
print("Most Expensive Project:", most_expensive_project["name"], "-", most_expensive_project["budget"])
print("Least Expensive Project:", least_expensive_project["name"], "-", least_expensive_project["budget"])

# TODO 12: Customer summary report
print("\n\nCustomer Summary Report:")
print("-" * 60)
for customer_id, customer_info in customers.items():
    customer_projects = projects.get(customer_id, [])
    customer_total_hours = sum(project["hours"] for project in customer_projects)
    customer_total_budget = sum(project["budget"] for project in customer_projects)

    print(f"{customer_id} - {customer_info['company_name']}")
    print(f"  Contact Person: {customer_info['contact_person']}")
    print(f"  Number of Projects: {len(customer_projects)}")
    print(f"  Total Hours: {customer_total_hours}")
    print(f"  Total Budget: ${customer_total_budget}")
    print()

# TODO 13: Create rate adjustments using dictionary comprehension
adjusted_rates = {service: rate * 1.1 for service, rate in services.items()}

print("\n\nAdjusted Service Rates (10% increase):")
print("-" * 60)
for service, rate in adjusted_rates.items():
    print(f"{service}: ${rate}")

# TODO 14: Filter customers using dictionary comprehension
active_customers = {customer_id: customer for customer_id, customer in customers.items() if len(projects.get(customer_id, [])) > 0}

print("\n\nActive Customers (with projects):")
print("-" * 60)
for customer_id, customer_info in active_customers.items():
    print(f"{customer_id}: {customer_info['company_name']}")

# TODO 15: Create project summaries using dictionary comprehension
customer_budgets = {customer_id: sum(project["budget"] for project in customer_projects) for customer_id, customer_projects in projects.items()}

print("\n\nCustomer Budget Totals:")
print("-" * 60)
for customer_id, budget_total in customer_budgets.items():
    print(f"{customer_id}: ${budget_total}")

# TODO 16: Service pricing tiers using dictionary comprehension
service_tiers = {
    service: "Premium" if rate >= 200 else "Standard" if rate >= 100 else "Basic"
    for service, rate in services.items()
}

print("\n\nService Pricing Tiers:")
print("-" * 60)
for service, tier in service_tiers.items():
    print(f"{service}: {tier}")

# TODO 17: Customer validation function
def validate_customer(customer_dict):
    required_fields = ["company_name", "contact_person", "email", "phone"]
    for field in required_fields:
        if field not in customer_dict or customer_dict[field] == "":
            return False
    return True

print("\n\nCustomer Validation:")
print("-" * 60)
for customer_id, customer_info in customers.items():
    print(f"{customer_id}: {validate_customer(customer_info)}")

# TODO 18: Project status tracking with loops and conditionals
status_list = ["active", "completed", "pending", "active", "completed", "pending"]
status_index = 0

for customer_projects in projects.values():
    for project in customer_projects:
        project["status"] = status_list[status_index]
        status_index += 1

status_counts = {}
for customer_projects in projects.values():
    for project in customer_projects:
        status = project["status"]
        if status in status_counts:
            status_counts[status] += 1
        else:
            status_counts[status] = 1

print("\n\nProject Status Summary:")
print("-" * 60)
for status, count in status_counts.items():
    print(f"{status}: {count}")

# TODO 19: Budget analysis function with aggregation
def analyze_customer_budgets(projects_dict):
    budget_analysis = {}

    for customer_id, customer_projects in projects_dict.items():
        total = 0
        count = 0

        for project in customer_projects:
            total += project["budget"]
            count += 1

        average = total / count if count > 0 else 0

        budget_analysis[customer_id] = {
            "total": total,
            "average": average,
            "count": count
        }

    return budget_analysis

budget_analysis = analyze_customer_budgets(projects)

print("\n\nDetailed Budget Analysis:")
print("-" * 60)
for customer_id, stats in budget_analysis.items():
    print(f"{customer_id}: {stats}")

# TODO 20: Service recommendation system
def recommend_services(customer_id, customers, projects, services):
    if customer_id not in customers:
        return ["Customer not found"]

    customer_projects = projects.get(customer_id, [])
    used_services = []

    for project in customer_projects:
        used_services.append(project["service"])

    if len(customer_projects) > 0:
        average_budget = sum(project["budget"] for project in customer_projects) / len(customer_projects)
    else:
        average_budget = 0

    recommended = []

    for service, rate in services.items():
        if service not in used_services:
            estimated_cost = rate * 50
            if average_budget == 0 or estimated_cost <= average_budget * 1.2:
                recommended.append(service)

    return recommended

print("\n\nService Recommendations:")
print("-" * 60)
for customer_id in customers:
    recommendations = recommend_services(customer_id, customers, projects, services)
    print(f"{customer_id}: {recommendations}")