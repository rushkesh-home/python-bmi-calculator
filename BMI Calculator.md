# BMI Calculator (Python CLI)

A simple command-line Python application that calculates an adult's Body Mass Index (BMI) using either **Metric** or **Imperial** units and classifies the result according to World Health Organization (WHO) standards.

## Features
- Supports both **Metric** (`kg` and `meters`) and **Imperial** (`lbs` and `inches`) measurement systems.
- Categorizes results into official WHO weight classes (Underweight, Normal weight, Overweight, and Obesity Classes I–III).
- Includes clear user prompts, formatted output (rounded to 2 decimal places), and a health screening disclaimer.

## Formulas Used
- **Metric:** \(\text{BMI} = \frac{\text{weight (kg)}}{\text{height (m)}^2}\)
- **Imperial:** \(\text{BMI} = \frac{\text{weight (lbs)}}{\text{height (in)}^2} \times 703\)

## WHO Weight Categories

| BMI Range | Category |
| :--- | :--- |
| Below 18.5 | Underweight |
| 18.5 – 24.9 | Normal weight |
| 25.0 – 29.9 | Overweight |
| 30.0 – 34.9 | Obese (Class I) |
| 35.0 – 39.9 | Obese (Class II) |
| 40.0 and above | Obese (Class III) |

## How to Run

### Prerequisites
- Python 3.x installed on your system.

### Steps
1. Clone this repository or download `bmi_calculator.py`:
   ```bash
   git clone https://github.com
   cd your-repo-name
   ```
2. Run the script in your terminal:
   ```bash
   python bmi_calculator.py
   ```

## Example Usage
```text
Choose measurement method (metric or imperial): metric
Enter your weight in kilograms (e.g., 70): 70
Enter your height in meters (e.g., 1.75): 1.75

Your BMI is: 22.86
Weight Category (WHO standards):
You have a normal weight.
```

## Disclaimer
BMI is a general screening guide for adults and does not measure body fat directly. It does not account for muscle mass, bone density, overall body composition, or ethnic and sex differences.
