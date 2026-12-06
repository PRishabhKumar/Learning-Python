import os

os.makedirs("tables", exist_ok=True)  # create the tables folder if it does not exist

def generate_tables(number=1):
    with open(f"tables/table_{number}.txt", 'w') as f:        
        for i in range(1, 11):
            string = f"{number} x {i} = {number*i}\n"
            f.write(string)

for i in range(1, 21):
    generate_tables(i)
print("All tables are generated and saved successfully in the 'tables' folders....")
