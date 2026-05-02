# Project Documentation

## Project Title
NASA Space Mission AI Risk Classifier

## Objective
The goal of this project is to build a simple working AI prototype that can classify risk during a space mission.

## Problem Being Solved
Space missions involve dangerous conditions such as low fuel, low oxygen, high radiation, weak communication, engine issues, and crew health problems. This prototype helps analyze those risks quickly.

## AI Technique Used
This project uses an explainable rule-based AI decision model. Each condition adds risk points when it crosses a safety threshold.

## Risk Scoring
- 0–3 points = Low Risk
- 4–8 points = Medium Risk
- 9+ points = High Risk

## Error Handling
The program validates numeric ranges and yes/no answers.

## Testing Plan

### Low Risk Test
Fuel 90, Oxygen 95, Temperature 20, Signal 90, Radiation 20, Engine no, Crew no.
Expected: Low Risk.

### Medium Risk Test
Fuel 30, Oxygen 85, Temperature -20, Signal 35, Radiation 70, Engine no, Crew no.
Expected: Medium Risk.

### High Risk Test
Fuel 15, Oxygen 35, Temperature 90, Signal 20, Radiation 90, Engine yes, Crew yes.
Expected: High Risk.

## Future Improvements
Future versions could include real mission sensor data, a dashboard, machine learning, automatic alerts, and data logging.
