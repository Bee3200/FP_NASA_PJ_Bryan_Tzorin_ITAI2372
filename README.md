# NASA Space Mission AI Risk Classifier

## Student Name
Bryan Tzorin

## Course
ITAI 2372

## Project Track
Implementation Track

## Project Description
This project is a working Python prototype for a NASA Space Mission AI Risk Classifier. The program evaluates mission conditions such as fuel level, oxygen level, temperature, communication signal strength, radiation level, engine warnings, and crew health issues.

The system classifies the mission as Low Risk, Medium Risk, or High Risk. It also explains the reason for the classification and provides a recommended action.

## How to Run the Code
1. Make sure Python 3 is installed.
2. Download or clone the repository.
3. Open the folder in VS Code or a terminal.
4. Run:

```bash
python mission_ai.py
```

## Example Input
```text
Fuel level percentage: 30
Oxygen level percentage: 85
External temperature in Celsius: -20
Communication signal strength percentage: 35
Radiation level index: 70
Is there an engine warning? no
Is there a crew health issue? no
```

## Example Output
```text
Risk Level: Medium Risk
Risk Score: 8
Reasons:
- Fuel level is low.
- Communication signal is weak.
- Radiation level is high.
Recommended Action:
Notify mission control, monitor affected systems closely, and prepare backup procedures.
```

## Limitations
This is a simplified academic prototype. A real NASA AI system would use live sensor data, larger datasets, machine learning models, and deeper validation.
