import random
print("====== PRODUCTION COUNTER SYSTEM ======")
target_units=int(input("Enter target units:"))
workers_per_shift=int(input("Enter workers per shift:"))
defect_rate=float(input("Enter defect rate:"))
total_production=0
total_defects=0
for shift in range(1,4):
    print(f"\n ====== SHIFT{shift} STARTED ======")
    shift_production=0
    shift_defects=0
    for cycle in range(1,21):
        if total_production>=target_units:
            print("\n Target Achieved!!")
            break
        produced_item=random.randint(5,15)
        defect_chance=random.randint(1,100)
        if defect_chance<=defect_rate:
            print(f"Cycle {cycle}:Defective item detected")
            shift_defects+=produced_item
            total_defects+=produced_item
            continue
        shift_production+=produced_item
        total_production+=produced_item
        print(f"Cycle {cycle}: Produced{produced_item}units")
    productivity=shift_production/workers_per_shift
    print(f"\nSHIFT {shift} SUMMARY")
    print(f"Production              :{shift_production}")
    print(f"Defects                 :{shift_defects}")
    print(f"Worker Productivity    :{productivity:.2f}")
    if total_production>=target_units:
        break
print("\n ====== FINAL REPORT=======")
print("Total Production:",total_production)
print("Total Defects:",total_defects)
if total_production>=target_units:
    print("Status:Target completed")
else:
    print("Status:Target not reached")