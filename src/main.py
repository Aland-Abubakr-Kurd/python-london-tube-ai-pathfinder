# Author: Aland Abubakr
# GitHub: https://github.com/Aland-Abubakr-Kurd

import math
import heapq

# Import the data objects we separated into tube_data.py
from tube_data import station_info, map_graph

# Class storing ANSI escape codes to format terminal text with colors and styles
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    MAGENTA = '\033[95m'

# Helper function to assign consistent visual colors to specific tube lines
def get_line_color(line_name):
    if line_name == "Central": return Colors.FAIL
    if line_name == "Piccadilly": return Colors.BLUE
    if line_name == "Victoria": return Colors.CYAN
    if line_name == "Suffragette": return Colors.GREEN
    if line_name == "Weaver": return Colors.MAGENTA
    return Colors.ENDC

# Wraps a station name in the color matching its primary line for display
def print_colored_station(station_name):
    lines = station_info.get(station_name, {}).get('lines', [])
    if not lines:
        return station_name

    color = get_line_color(lines[0])
    return f"{color}{station_name}{Colors.ENDC}"

# Utility function to pause the terminal until the user is ready
def wait_for_continue():
    while True:
        response = input(f"{Colors.CYAN}Type 'c' and press Enter to continue...{Colors.ENDC} ").strip().lower()
        if response == 'c':
            break
        else:
            print(f"{Colors.FAIL}Please type 'c' to continue.{Colors.ENDC}")

# Calculates estimated geographical distance between two stations to guide the A* pathfinding
def heuristic(current_node, target_node):
    x1, y1 = station_info[current_node]['coords']
    x2, y2 = station_info[target_node]['coords']
    distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    return distance * 0.3

# Traces backwards from the destination node to build the final list of stations in order
def reconstruct_path(came_from, current, total_cost):
    total_path = [current]
    while current in came_from:
        current = came_from[current]
        total_path.append(current)
    total_path.reverse()
    return total_path, total_cost

# Checks if the final calculated route relies on any out-of-station walking (OSI)
def path_contains_walking(path):
    for i in range(len(path) - 1):
        curr = path[i]
        next_st = path[i + 1]

        neighbors = map_graph.get(curr, [])
        for n in neighbors:
            if n['neighbor'] == next_st and n['type'] == 'walk':
                return True
    return False

# Reorganizes station_info into a dictionary grouped by line names
def get_stations_by_line():
    lines_dict = {}
    for station, info in station_info.items():
        for line in info['lines']:
            if line not in lines_dict:
                lines_dict[line] = []
            lines_dict[line].append(station)

    for line in lines_dict:
        lines_dict[line].sort()

    return lines_dict

# Prints out a formatted list of stations that meet a certain criteria (e.g., accessible, national rail)
def list_special_stations(feature_key, feature_value=True, description=""):
    print(f"\n{Colors.HEADER}=== {description} (By Line) ==={Colors.ENDC}")

    stations_by_line = {}

    for station, info in station_info.items():
        val = info.get(feature_key)

        if val == feature_value or (feature_value == 'ANY_ACCESS' and val != 'none'):

            extra_info = ""
            if feature_key == 'accessibility':
                acc_type = station_info[station]['accessibility']
                if acc_type == 'st_to_train':
                    extra_info = f" ({Colors.BLUE}Street to Train{Colors.ENDC})"
                elif acc_type == 'st_to_platform':
                    extra_info = f" (Street to Platform)"

            for line in info['lines']:
                if line not in stations_by_line:
                    stations_by_line[line] = []

                stations_by_line[line].append(f"{station}{extra_info}")

    sorted_lines = sorted(stations_by_line.keys())

    if not sorted_lines:
        print(f"   {Colors.FAIL}None found.{Colors.ENDC}")
        return

    for line in sorted_lines:
        color = get_line_color(line)
        print(f"\n{color}{Colors.BOLD}--- {line} Line ---{Colors.ENDC}")

        for st_str in sorted(stations_by_line[line]):
            print(f"   • {st_str}")

    print(f"\n{Colors.HEADER}==================================={Colors.ENDC}\n")

# Interactive menu handling for users to select a specific station by picking its line first
def select_station_by_line(prompt_text):
    lines_dict = get_stations_by_line()
    line_names = sorted(lines_dict.keys())

    while True:
        print(f"\n{Colors.CYAN}{prompt_text}{Colors.ENDC}")
        print(f"{Colors.HEADER}Select a line:{Colors.ENDC}")

        for idx, line_name in enumerate(line_names, 1):
            color = get_line_color(line_name)
            print(f"  {idx}. {color}{line_name}{Colors.ENDC}")

        print(f"\n  Type '{Colors.WARNING}menu{Colors.ENDC}' to go back")

        line_choice = input(f"\n{Colors.BOLD}Enter line number: {Colors.ENDC}").strip().lower()

        if line_choice in ['menu', 'back']:
            return 'menu'
        if line_choice == 'exit':
            return 'exit'

        if not line_choice.isdigit() or int(line_choice) < 1 or int(line_choice) > len(line_names):
            print(f"{Colors.FAIL}Invalid choice. Please enter a number between 1 and {len(line_names)}.{Colors.ENDC}")
            continue

        selected_line = line_names[int(line_choice) - 1]
        stations_on_line = lines_dict[selected_line]

        while True:
            print(f"\n{Colors.CYAN}Stations on {get_line_color(selected_line)}{selected_line} Line{Colors.ENDC}:")
            print(f"{Colors.HEADER}{'─' * 50}{Colors.ENDC}")

            for idx, station in enumerate(stations_on_line, 1):
                acc = station_info[station]['accessibility']
                acc_icon = ""
                if acc == 'st_to_train':
                    acc_icon = f" {Colors.BLUE}♿{Colors.ENDC}"
                elif acc == 'st_to_platform':
                    acc_icon = " ♿"

                print(f"  {idx:2d}. {station}{acc_icon}")

            print(f"\n  Type '{Colors.WARNING}back{Colors.ENDC}' to choose different line")
            print(f"  Type '{Colors.WARNING}menu{Colors.ENDC}' to return to main menu")

            station_choice = input(f"\n{Colors.BOLD}Enter station number: {Colors.ENDC}").strip().lower()

            if station_choice == 'back':
                break
            if station_choice == 'menu':
                return 'menu'
            if station_choice == 'exit':
                return 'exit'

            if not station_choice.isdigit() or int(station_choice) < 1 or int(station_choice) > len(stations_on_line):
                print(
                    f"{Colors.FAIL}Invalid choice. Please enter a number between 1 and {len(stations_on_line)}.{Colors.ENDC}")
                continue

            selected_station = stations_on_line[int(station_choice) - 1]
            return selected_station

# The core A* pathfinding algorithm determining the fastest route
# Allows for dynamic edge filtering (e.g., ignoring walking routes or inaccessible stations)
def a_star_search(start, goal, avoid_walking=False, access_req='3'):
    open_set = []
    heapq.heappush(open_set, (0, start))
    came_from = {}

    g_score = {station: float('inf') for station in station_info}
    g_score[start] = 0

    f_score = {station: float('inf') for station in station_info}
    f_score[start] = heuristic(start, goal)

    while open_set:
        current_f, current = heapq.heappop(open_set)

        if current == goal:
            return reconstruct_path(came_from, current, g_score[current])

        if current in map_graph:
            for neighbor_info in map_graph[current]:
                neighbor = neighbor_info['neighbor']
                travel_time = neighbor_info['cost']
                connection_type = neighbor_info['type']

                if avoid_walking and connection_type == 'walk':
                    continue

                if connection_type == 'walk' and access_req != '3':
                    curr_acc = station_info[current]['accessibility']
                    next_acc = station_info[neighbor]['accessibility']

                    if access_req == '1':
                        if curr_acc != 'st_to_train' or next_acc != 'st_to_train':
                            continue

                    elif access_req == '2':
                        if curr_acc == 'none' or next_acc == 'none':
                            continue

                stop_penalty = 2 if connection_type in ['tube', 'overground'] else 0

                tentative_g_score = g_score[current] + travel_time + stop_penalty

                if tentative_g_score < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g_score
                    f_score[neighbor] = tentative_g_score + heuristic(neighbor, goal)
                    heapq.heappush(open_set, (f_score[neighbor], neighbor))

    return None, float('inf')

# Main application loop driving the user interactions
def main():
    print(f"{Colors.HEADER}{Colors.BOLD}==========================================")
    print("      LONDON TUBE AI PATHFINDER      ")
    print(f"=========================================={Colors.ENDC}")

    while True:
        print(f"\n{Colors.CYAN}Options:{Colors.ENDC}")
        print("1. Find a Route")
        print("2. List National Rail Interchange Stations")
        print("3. List Wheelchair Accessible Stations")
        print(f"Type '{Colors.WARNING}exit{Colors.ENDC}' to quit program.")

        choice = input(f"\n{Colors.BOLD}Enter choice (1/2/3): {Colors.ENDC}").strip().lower()

        if choice == 'exit':
            print(f"{Colors.HEADER}Goodbye! Safe travels.{Colors.ENDC}")
            break

        elif choice == '2':
            list_special_stations('has_rail', True, "National Rail Interchanges")
            wait_for_continue()
            continue

        elif choice == '3':
            list_special_stations('accessibility', 'ANY_ACCESS', "Step-Free Access")
            wait_for_continue()
            continue

        elif choice == '1':
            print(f"\n{Colors.HEADER}--- Plan Your Journey ---{Colors.ENDC}")
            print(f"(Type '{Colors.WARNING}menu{Colors.ENDC}' at any time to go back)")

            print("\nAccessibility Requirement:")
            print("1. Street to Train (Blue Icon)")
            print("2. Street to Platform (White Icon)")
            print("3. None (I can use stairs)")

            acc_choice = input("Select level (1/2/3): ").strip()
            if acc_choice in ['menu', 'back', 'exit']: continue
            if acc_choice not in ['1', '2', '3']: acc_choice = '3'

            start = None
            while start is None:
                user_start = select_station_by_line("SELECT YOUR START STATION")

                if user_start == 'menu':
                    start = 'menu'
                    break
                if user_start == 'exit': return

                st_acc = station_info[user_start]['accessibility']
                is_bad = False

                if acc_choice == '1' and st_acc != 'st_to_train':
                    is_bad = True
                elif acc_choice == '2' and st_acc == 'none':
                    is_bad = True

                if is_bad:
                    print(
                        f"\n{Colors.FAIL}⚠️  WARNING: {user_start} does not meet your accessibility needs.{Colors.ENDC}")
                    print("1. Continue with this station anyway")
                    print("2. Choose a different station")

                    sub_choice = input(f"\n{Colors.BOLD}Choose (1/2): {Colors.ENDC}").strip()
                    if sub_choice == '1':
                        start = user_start
                    else:
                        continue
                else:
                    start = user_start

            if start == 'menu': continue

            end = None
            while end is None:
                user_end = select_station_by_line("SELECT YOUR DESTINATION STATION")

                if user_end == 'menu':
                    end = 'menu'
                    break
                if user_end == 'exit': return

                if user_end.lower() == start.lower():
                    print(f"\n{Colors.FAIL}⚠️  Destination cannot be the same as start station!{Colors.ENDC}")
                    continue

                end_acc = station_info[user_end]['accessibility']
                is_bad = False

                if acc_choice == '1' and end_acc != 'st_to_train':
                    is_bad = True
                elif acc_choice == '2' and end_acc == 'none':
                    is_bad = True

                if is_bad:
                    print(
                        f"\n{Colors.FAIL}⚠️  WARNING: {user_end} does not meet your accessibility needs.{Colors.ENDC}")
                    print("1. Continue with this station anyway")
                    print("2. Choose a different station")

                    sub_choice = input(f"\n{Colors.BOLD}Choose (1/2): {Colors.ENDC}").strip()
                    if sub_choice == '1':
                        end = user_end
                    else:
                        continue
                else:
                    end = user_end

            if end == 'menu': continue

            print(f"\n{Colors.GREEN}Calculating routes...{Colors.ENDC}")

            path_accessible, cost_accessible = a_star_search(start, end, avoid_walking=False, access_req=acc_choice)
            path_shortest, cost_shortest = a_star_search(start, end, avoid_walking=False, access_req='3')

            user_chose_accessible = True

            if acc_choice != '3':
                if not path_accessible and not path_shortest:
                    print(f"{Colors.FAIL}No route found between these stations!{Colors.ENDC}")
                    continue
                elif not path_accessible and path_shortest:
                    print(f"{Colors.WARNING}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Colors.ENDC}")
                    print(f"{Colors.FAIL}⚠️  NO ACCESSIBLE ROUTE AVAILABLE{Colors.ENDC}")
                    print(f"{Colors.WARNING}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Colors.ENDC}\n")
                    print("Unfortunately, there is no route that meets your accessibility requirements. "
                          "Probably there is an interchange station that require outside walking with no accessibility ")

                    print(f"{Colors.CYAN}Available Route (does NOT meet accessibility needs):{Colors.ENDC}")
                    colored_path_short = [print_colored_station(s) for s in path_shortest]
                    print(f"   {' -> '.join(colored_path_short)}")
                    print(f"   Time: {Colors.BOLD}{cost_shortest} minutes{Colors.ENDC}\n")

                    proceed_choice = input(
                        f"{Colors.BOLD}Would you like to use this non-accessible route? (y/n): {Colors.ENDC}").strip().lower()

                    if proceed_choice != 'y':
                        print(f"{Colors.CYAN}Returning to menu...{Colors.ENDC}")
                        continue

                    path = path_shortest
                    cost = cost_shortest
                    user_chose_accessible = False

                elif path_accessible and not path_shortest:
                    path = path_accessible
                    cost = cost_accessible
                else:
                    if cost_accessible == cost_shortest or path_accessible == path_shortest:
                        print(
                            f"{Colors.GREEN}✓ Good news! The fastest route meets your accessibility needs.{Colors.ENDC}\n")
                        path = path_accessible
                        cost = cost_accessible
                    else:
                        print(f"{Colors.CYAN}Two routes available:{Colors.ENDC}\n")
                        print(f"{Colors.GREEN}1. Accessible Route{Colors.ENDC} (meets requirements)")
                        colored_path_acc = [print_colored_station(s) for s in path_accessible]
                        print(f"   {' -> '.join(colored_path_acc)}")
                        print(f"   Time: {Colors.BOLD}{cost_accessible} minutes{Colors.ENDC}")

                        print(f"\n{Colors.WARNING}2. Shorter Route{Colors.ENDC} (NOT accessible)")
                        colored_path_short = [print_colored_station(s) for s in path_shortest]
                        print(f"   {' -> '.join(colored_path_short)}")
                        print(f"   Time: {Colors.BOLD}{cost_shortest} minutes{Colors.ENDC}")
                        print(
                            f"   {Colors.FAIL}(Saves {cost_accessible - cost_shortest} minutes but NOT accessible){Colors.ENDC}")

                        route_choice = input(
                            f"\n{Colors.BOLD}Choose route (1 for accessible, 2 for shorter): {Colors.ENDC}").strip()

                        if route_choice == '2':
                            path = path_shortest
                            cost = cost_shortest
                            user_chose_accessible = False
                        else:
                            path = path_accessible
                            cost = cost_accessible
                            user_chose_accessible = True
            else:
                if not path_shortest:
                    print(f"{Colors.FAIL}No route found between these stations!{Colors.ENDC}")
                    continue
                path = path_shortest
                cost = cost_shortest
                user_chose_accessible = False

            if path_contains_walking(path) and user_chose_accessible:
                print(
                    f"\n{Colors.WARNING}️  Note: The accessible route includes walking outside (Out-of-Station Interchange).{Colors.ENDC}")
                user_pref = input("Are you okay with walking between stations? (y/n): ").strip().lower()

                if user_pref == 'menu': continue

                if user_pref == 'n':
                    print(f"{Colors.GREEN}Recalculating route without walking...{Colors.ENDC}")
                    path_no_walk, cost_no_walk = a_star_search(start, end, avoid_walking=True, access_req=acc_choice)

                    if path_no_walk:
                        path = path_no_walk
                        cost = cost_no_walk
                    else:
                        print(f"{Colors.FAIL}Sorry, there is no route possible without walking.{Colors.ENDC}")
                        print("Showing the walking route instead.")

            print(f"\n{Colors.BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Colors.ENDC}")
            print(f"{Colors.BOLD}  YOUR ROUTE:{Colors.ENDC}")
            print(f"{Colors.BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Colors.ENDC}")
            colored_path = [print_colored_station(s) for s in path]
            print(" -> ".join(colored_path))

            num_stations = len(path)
            num_changes = 0
            lines_used = set()
            current_line = None
            has_walking = False

            for i in range(len(path) - 1):
                curr = path[i]
                next_st = path[i + 1]
                for neighbor_info in map_graph.get(curr, []):
                    if neighbor_info['neighbor'] == next_st:
                        line = neighbor_info['line']
                        conn_type = neighbor_info['type']
                        if conn_type == 'walk': has_walking = True
                        if line != 'OSI':
                            lines_used.add(line)
                            if current_line and current_line != line:
                                num_changes += 1
                            current_line = line
                        break

            print(f"\n{Colors.CYAN}Journey Summary:{Colors.ENDC}")
            print(f"  • Total Stations: {num_stations}")
            print(f"  • Line Changes: {num_changes}")
            print(f"  • Lines Used: {', '.join(sorted(lines_used))}")
            if has_walking:
                print(f"  • {Colors.WARNING}Includes out-of-station interchange (walking){Colors.ENDC}")

            print(f"\n{Colors.BOLD}️  Estimated Time: {cost} minutes{Colors.ENDC}")
            print(f"{Colors.BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Colors.ENDC}")

            print()
            wait_for_continue()

        else:
            print(f"{Colors.FAIL}Invalid choice.{Colors.ENDC}")

if __name__ == "__main__":
    main()