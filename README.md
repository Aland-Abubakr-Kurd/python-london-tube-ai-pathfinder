# Python London Tube AI Pathfinder

This system simulates an intelligent route planner for a metro network inspired by the London Underground. It uses the A* (A-Star) pathfinding algorithm to determine optimal routes between stations while considering multiple real-world constraints such as travel time, accessibility, and walking connections.

---

## • Features

- A* pathfinding algorithm for optimal routing
- Accessibility-aware route planning
- Optional avoidance of walking routes
- Multiple route comparisons (accessible vs shortest)
- Colored terminal interface for better UX
- Journey summary (stations, time, line changes)

---

## • Notes

- This is a simulation project, not an official journey planner
- Travel times and coordinates are approximate and simplified
- The dataset represents only a section of the London Underground
- The focus is on algorithm design and problem-solving, not real-world accuracy

---

## • Map Data & Coordinates

This project uses a simplified representation of the London Underground map for educational purposes. The selected section roughly corresponds to a portion of the map (e.g., around A6–B8)
- Map Reference
Official full London Tube Map (by TfL):
https://tfl.gov.uk/maps/track/tube-map

- Custom Coordinate Map
Station coordinates were manually mapped on a custom grid system (0–100 range) based on a section of the official London Tube map. These coordinates are used by the A* algorithm as a heuristic to estimate distances between stations. The modified version of the map with coordinate overlays is included in this repository to illustrate how the pathfinding system works.

Note: The base map is provided by Transport for London (TfL).
This version is used strictly for educational purposes and has been annotated with coordinates for algorithmic demonstration.

---

## • About This Project

This project was developed as part of an Artificial Intelligence class.
The main goal was to apply AI concepts, specifically pathfinding algorithms to a real world scenario.

AI tools were used to assist with certain implementation details and mathematical concepts (particularly the A* heuristic and optimization logic) and Python specific structures were developed with the assistance of AI tools.

---

## • How to Run

1. Clone the repository

2. Open the project in your IDE

3. Run the `main.py` file

---

## • License

This project is licensed under the MIT License — feel free to use and modify it with proper credit.