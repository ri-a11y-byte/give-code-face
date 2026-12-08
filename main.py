distance_km = float(input("Enter distance in km: "))
is_peak = input("Is it peak time? (yes/no): ").strip().lower()
is_student = input("Are you a student? (yes/no): ").strip().lower()

if distance_km <= 0:
    print("Invalid input: Distance must be greater than 0 km.")
else:
    if distance_km <= 5 and is_peak == "yes":
        base_fare = 6.00
    elif distance_km <= 5 and is_peak == "no":
        base_fare = 4.50
    else:
        base_fare = 5.00 + (distance_km * 1.20)

    if is_student == "yes":
        final_fare = base_fare * 0.80
    else:
        final_fare = base_fare

    print(f"Estimated trotro fare: GH₵{final_fare:.2f}")
