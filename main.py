print("Welcome to FleetBridge")
forklift = {
    "brand": "HELT",
    "capacity":3,
    "monthly_rent":11000000,
    "status":"available"
}

print(forklift)

forklifts = [
    {
        "brand":"HELT" ,
        "monthly_rent":11000000,
        "status": "rented"
    },
    {
                "brand":"toyota" ,
                "monthly_rent":15000000 ,
                "status": "available"
    },
    {
                  "brand":"hangcha" ,
                 "monthly_rent":13000000,
                 "status": "rented" 
    },
    {
                   "brand":"komatsu",
                  "monthly_rent":12000000,
                  "status":"available"
    },
]
print(forklifts[0])

for forklift in forklifts:
     print(forklift["brand"],forklift["monthly_rent"])
total_rent = 0

for forklift in forklifts:
     total_rent += forklift["monthly_rent"]

print(total_rent)    
actual_rent = 0

for forklift in forklifts:
         if forklift["status"] == "rented":
              actual_rent += forklift["monthly_rent"] 

print(actual_rent)        
total_count = len(forklifts)
print(total_count)
rented_count = 0

for forklift in forklifts:
      if forklift["status"] == "rented":
       rented_count += 1
print(rented_count)
occupancy_rate = rented_count / total_count *100  
print(occupancy_rate) 
available_count = total_count = total_count - rented_count
print(available_count) 
print("===== FleetBridge =====")

print(f"Total forklifts: {total_count}")
print(f"Rented forklifts: {rented_count}")
print(f"Potential rent : {total_rent:,}VND")
print(f"Contracted rent: {actual_rent:,}VND")
print(f"Occupancy rate: {occupancy_rate:.1f}%")
print(f"Available forklifts:{available_count:,}")



     