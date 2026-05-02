"""
NASA Space Mission AI Risk Classifier
ITAI 2372 - Implementation Track

This prototype uses an explainable rule-based AI decision model to classify
space mission risk as Low, Medium, or High based on mission conditions.
"""

def get_float_input(prompt, min_value=None, max_value=None):
    """Safely collect numeric input from the user with validation."""
    while True:
        try:
            value = float(input(prompt))
            if min_value is not None and value < min_value:
                print(f"Error: Value must be at least {min_value}. Please try again.")
                continue
            if max_value is not None and value > max_value:
                print(f"Error: Value must be no more than {max_value}. Please try again.")
                continue
            return value
        except ValueError:
            print("Error: Please enter a valid number.")


def get_yes_no_input(prompt):
    """Collect yes/no input and return True for yes and False for no."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ["yes", "y"]:
            return True
        if answer in ["no", "n"]:
            return False
        print("Error: Please enter yes or no.")


def classify_mission_risk(fuel, oxygen, temperature, signal, radiation, engine_warning, crew_issue):
    """Classify mission risk using an explainable scoring model."""
    risk_score = 0
    reasons = []

    if fuel < 20:
        risk_score += 4
        reasons.append("Critical fuel level detected.")
    elif fuel < 35:
        risk_score += 3
        reasons.append("Fuel level is low.")
    elif fuel < 50:
        risk_score += 1
        reasons.append("Fuel level is below ideal range.")

    if oxygen < 40:
        risk_score += 4
        reasons.append("Critical oxygen level detected.")
    elif oxygen < 60:
        risk_score += 3
        reasons.append("Oxygen level is low.")
    elif oxygen < 75:
        risk_score += 1
        reasons.append("Oxygen level is below ideal range.")

    if temperature < -80 or temperature > 80:
        risk_score += 4
        reasons.append("Temperature is in a dangerous range.")
    elif temperature < -40 or temperature > 50:
        risk_score += 2
        reasons.append("Temperature is outside the safe operating range.")

    if signal < 25:
        risk_score += 4
        reasons.append("Critical communication signal loss risk.")
    elif signal < 45:
        risk_score += 2
        reasons.append("Communication signal is weak.")

    if radiation > 85:
        risk_score += 4
        reasons.append("Critical radiation exposure detected.")
    elif radiation > 65:
        risk_score += 3
        reasons.append("Radiation level is high.")
    elif radiation > 45:
        risk_score += 1
        reasons.append("Radiation level is elevated.")

    if engine_warning:
        risk_score += 4
        reasons.append("Engine warning reported.")

    if crew_issue:
        risk_score += 4
        reasons.append("Crew health issue reported.")

    if risk_score <= 3:
        risk_level = "Low Risk"
        recommendation = "Continue normal mission operations while maintaining routine monitoring."
    elif risk_score <= 8:
        risk_level = "Medium Risk"
        recommendation = "Notify mission control, monitor affected systems closely, and prepare backup procedures."
    else:
        risk_level = "High Risk"
        recommendation = "Alert mission control immediately, prioritize crew safety, and begin emergency response procedures."

    if not reasons:
        reasons.append("All mission conditions are within normal operating ranges.")

    return risk_level, risk_score, reasons, recommendation


def main():
    """Main program function."""
    print("=" * 60)
    print("NASA Space Mission AI Risk Classifier")
    print("=" * 60)
    print("Enter current mission conditions below.")
    print("The system will classify the mission risk level.\n")

    fuel = get_float_input("Fuel level percentage (0-100): ", 0, 100)
    oxygen = get_float_input("Oxygen level percentage (0-100): ", 0, 100)
    temperature = get_float_input("External temperature in Celsius (-150 to 150): ", -150, 150)
    signal = get_float_input("Communication signal strength percentage (0-100): ", 0, 100)
    radiation = get_float_input("Radiation level index (0-100): ", 0, 100)
    engine_warning = get_yes_no_input("Is there an engine warning? (yes/no): ")
    crew_issue = get_yes_no_input("Is there a crew health issue? (yes/no): ")

    risk_level, risk_score, reasons, recommendation = classify_mission_risk(
        fuel, oxygen, temperature, signal, radiation, engine_warning, crew_issue
    )

    print("\n" + "=" * 60)
    print("MISSION AI RISK REPORT")
    print("=" * 60)
    print(f"Risk Level: {risk_level}")
    print(f"Risk Score: {risk_score}")
    print("\nReasons:")
    for reason in reasons:
        print(f"- {reason}")
    print("\nRecommended Action:")
    print(recommendation)
    print("=" * 60)


if __name__ == "__main__":
    main()
