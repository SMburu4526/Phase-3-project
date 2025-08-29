from models.locker import Locker

def initialize():
    Locker.create_table()

def create_record():
    name = input("Enter player name: ")
    sport = input("Enter sport: ")
    equipment = input("Enter equipment (comma separated): ")
    locker = Locker.create(name, sport, equipment)
    print(f" Created: {locker}")

def print_records():
    lockers = Locker.all()
    if lockers:
        for l in lockers:
            print(l)
    else:
        print("No lockers found.")

def search_database():
    name = input("Enter player name to search: ")
    locker = Locker.find_by_name(name)
    if locker:
        print(locker)
    else:
        print("No record found.")

def update_record():
    name = input("Enter player name to update: ")
    locker = Locker.find_by_name(name)
    if not locker:
        print("Player not found.")
        return
    new_name = input(f"New name (leave blank to keep '{locker.player_name}'): ") or locker.player_name
    new_sport = input(f"New sport (leave blank to keep '{locker.sport}'): ") or locker.sport
    new_equipment = input(f"New equipment (leave blank to keep '{locker.equipment}'): ") or locker.equipment
    locker.update(new_name, new_sport, new_equipment)
    print("Updated record:", locker)

def delete_record():
    name = input("Enter player name to delete: ")
    locker = Locker.find_by_name(name)
    if locker:
        locker.delete()
        print(f" Deleted record for {name}")
    else:
        print(" Player not found.")

def exit_program():
    print("Goodbye!")
    exit()
