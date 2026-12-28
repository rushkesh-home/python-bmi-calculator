print("This app calculates your Body Mass Index (BMI) and shows your weight category.\n")
method = input("Please choose the method of measurement (metric or imperial): ").strip().lower()
if method == "metric":
    weight = float(input("Enter your weight in kilograms (e.g., 70): "))
    height = float(input("Enter your height in meters (e.g., 1.75): "))
    bmi = weight / (height ** 2)
elif method == "imperial":
    weight = float(input("Enter your weight in pounds (e.g., 154): "))
    height = float(input("Enter your height in inches (e.g., 69): "))
    bmi = (weight / (height ** 2)) * 703
else:
    print("Invalid method. Please restart and type 'metric' or 'imperial'.")
    exit()

print(f"Your BMI is: {bmi:.2f}")

print("Weight Categories as per WHO standards:")
if bmi < 18.5:
    print("You are underweight.")
elif 18.5 <= bmi < 25:
    print("You have a normal weight.")
elif 25 <= bmi < 29.9:
    print("You are overweight.")
elif 30 <= bmi < 34.9:
    print("You are obese (Class I).")
elif 35 <= bmi < 39.9:
    print("You are obese (Class II).")
else:
    print("You are obese (Class III).")

print("\nNote: BMI is a general screening guide for adults and does not measure body fat directly. And it does not take into account muscle mass, bone density, overall body composition, and racial and sex differences.")