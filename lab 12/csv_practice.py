#Reflection Question 1:
#Python is better for automating repetitive tasks.
#Excel is better for viewing and editing data.

#Reflection Question 2:
#A business can use append mode to track daily sales.
#It saves new records without deleting old ones.

#AI Use Disclosure:
#I used ChatGPT for coding assistance and debugging.





import csv
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Exercise 2: Read and Print Raw Rows

print("Exercise 2: Read and Print Raw Rows")

with open("data/sales.csv", "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)

# Exercise 3: Skip the Header

print("\nExercise 3: Skip the Header")

with open("data/sales.csv", "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.reader(file)

    header = next(reader)
    print("Header:", header)

    for row in reader:
        print(row)

# Exercise 4: Compute Totals

print("\nExercise 4: Compute Totals")

total_revenue = 0

with open("data/sales.csv", "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.reader(file)
    next(reader)

    for row in reader:
        product = row[0]
        price = float(row[1])
        quantity = int(row[2])

        total = price * quantity
        total_revenue += total

        print(f"{product}: {quantity} units x ${price:.2f} = ${total:.2f}")

print(f"Total Revenue: ${total_revenue:.2f}")

# Exercise 5: Filter and Write

print("\nExercise 5: Filter and Write")

original_count = 0
written_count = 0

with open("data/sales.csv", "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.reader(file)
    next(reader)

    with open("data/cleaned.csv", "w", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(["Product", "Price", "Qty", "Total"])

        for row in reader:
            product = row[0]
            price = float(row[1])
            quantity = int(row[2])
            total = price * quantity

            original_count += 1

            if total > 100:
                writer.writerow([product, price, quantity, f"{total:.2f}"])
                written_count += 1

print(f"Rows written: {written_count}")
print(f"Original rows: {original_count}")

# Exercise 6: csv.DictReader

print("\nExercise 6: csv.DictReader")

dict_total = 0

with open("data/sales.csv", "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])

        total = price * quantity
        dict_total += total

        print(f"{product}: {quantity} units x ${price:.2f} = ${total:.2f}")

print(f"Total Revenue: ${dict_total:.2f}")

# Exercise 7: Sales Summary by Product

print("\nExercise 7: Sales Summary by Product")

summary = {}

with open("data/sales.csv", "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])

        total = price * quantity

        if product in summary:
            summary[product] += total
        else:
            summary[product] = total

for product in sorted(summary):
    print(f"{product}: ${summary[product]:.2f}")

# Exercise 8: Append Mode Log

from datetime import datetime

print("\nExercise 8: Append Mode Log")

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with open("data/run_log.txt", "a") as file:
    file.write(f"{timestamp} - Total Revenue: ${total_revenue:.2f}\n")

print("Run log updated successfully!")