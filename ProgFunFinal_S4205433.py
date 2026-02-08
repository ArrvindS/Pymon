# Name : Arrvind Sethuraman
# Student ID :- S4205433
# Attempted until PART 4 - COMPLETED until PART 4
# Tested all scenarios possible I was unable to find any possible situations where code failed
# Met most of the requirements needed for the project and wherever necessary took measure or assumptions based on the logice
# My basic approach to the code was to break down into multiple blocks of logic/ functions , so functionality no matter how big or small I tried to break it down into small parts.
# Had some difficulties working on Part 2 and Part 4 with randomization of location and race mode logic but was eventually able to overcome it.
# References:
# 1) Learnpython.org . (Online)( https://www.learnpython.org ) ( Accessed 1st November)
# 2) Refactoring: Improving the Design of Existing Code by Martin Fowler, Kent Beck, John Brant,William Opdyke, Don Roberts 2012. (Available online)(Accessed 2nd November)(https://www.google.com.au/books/edition/Refactoring/HmrDHwgkbPsC?hl=en&gbpv=1)
""" NOTE : I was not able to show some functionality of my code during presentation ,functionality like picking up apple and getting energy added also was not able to -
 show adaptation of pet after a win in the challenge (unfortunately I lost all the time during the demo),also was unable to show the switch to bench pymon once we lose a pymon to the wild.
 Location where randomized on every run which I showcased so apple was not found so was unable to show what happens if we pick and use apple
 Stats get generated at the end of each run or when we lose all energy and pymon returns to the wild."""


import csv
import os
import random
import time
import sys
from datetime import datetime

#Exceptions
class InvalidDirectionException(Exception):
    pass

class InvalidInputFileFormat(Exception):
    pass

#Class Location
class Location :

    #Constructor
    def __init__(self,name , description):


        self.name = name
        self.description = description

        self.doors = {
            "west" : None,
            "east" : None,
            "north" : None ,
            "south" : None
        }

        self.creatures = []
        self.items = []

    def get_name(self):
        return self.name

    def get_description(self):
        return self.description

    def get_creatures(self):
        return self.creatures

    # Connecting to the other direction once users enter a direction
    def connect(self, direction, location):
        if direction not in self.doors:
            print(" Error not a valid Direction ")
            return
        self.doors[direction] = location
        opposite = {"west": "east", "north": "south", "east": "west", "south": "north"}
        opp = opposite.get(direction)
        if opp:
            location.doors[opp] = self

    def add_creatures(self,new_creature):
        self.creatures.append(new_creature)

    def remove_creatures(self, c):
        if c in self.creatures:
            self.creatures.remove(c)

    #Getting the door information of direction entered
    def get_door(self,direction):
        return self.doors.get(direction,None)

    #Displaying Location details
    def display_details(self):
        print(f" You are at {self.name} , {self.description}")
        if self.creatures:
            print(" Creatures here:")
            for c in self.creatures: print(f"  - {c.nickname}")
        else:
            print(" No creatures found here.")
        if self.items:
            print(" Items here:")
            for i in self.items: print(f"  - {i.name}")
        else:
            print(" No items found here.")

    def add_item(self, i):
        self.items.append(i)

    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)

#Class Creature
class Creature:

    #Constructor
    def __init__(self,nickname , description,adoptable=False , location = None):

        self.nickname = nickname
        self.description = description
        self.adoptable = adoptable
        self.location = location

    def get_nickname(self):
        return self.nickname

    def get_description(self):
        return self.description

    def get_location(self):
        return self.location


    def set_location(self, new_location):
        self.location = new_location

#Class Item
class Item:

    #Constructor
    def __init__(self,name ,pickable = True):
        self.name = name
        self.pickable = pickable


#Class Pymon
class Pymon(Creature):

    #Constructor
    def __init__(self, nickname, description, location = None,speed = 5.0):
        super().__init__(nickname, description,True, location)

        self.max_energy = 3
        self.current_energy = 3
        self.speed = float(speed)
        self.inventory = []
        self.pets = []
        self.move_counter = 0
        self.pogo_active = False
        self.race_record = {"wins":0,"losses":0,"draws":0}

    #Move logic of Pymon
    def move(self , direction ):

        if not hasattr(self, "move_counter"):
            self.move_counter = 0

        if not self.location:
            print(f"{self.nickname} has no starting location ")
            return False

        if direction not in ["west","north","east","south"]:
            raise InvalidDirectionException(" Invalid direction keyword ")


        new_location = self.location.get_door(direction)

        if new_location is not None:

            if self in self.location.creatures:
                self.location.creatures.remove(self)


            self.set_location(new_location)


            new_location.add_creatures(self)

            self.move_counter += 1
            # energy decreases every 2 moves
            if self.move_counter % 2 == 0:
                self.current_energy -= 1

                if self.current_energy < 0:
                    self.current_energy = 0

                print(f" {self.nickname}'s energy decreased by 1 due to movement. Current energy: {self.current_energy}/{self.max_energy}")



            print(f" You have travelled {direction} and arrived at the {new_location.name}")
            return True
        else:
         raise InvalidDirectionException(f"No door found to the {direction}.")

    #Inspecting the Pymon
    def inspect(self):
        #Displays the Pymon's details
        print(f"\n--- PYMON INSPECTION ---")
        print(f"Hi Player, my name is {self.nickname}, I am {self.description}.")
        print(f"My energy level is {self.current_energy}/{self.max_energy}.")
        print("What can I do to help you?")
        print(f"------------------------")

    #Pick up logic
    def pick_item(self, item_name):
        location = self.location
        if not location:
            print(" Error: Pymon has no location.")
            return False

        for item in location.items:
            if item.name.lower() == item_name.lower():
                if item.pickable:
                    self.inventory.append(item)
                    location.remove_item(item)
                    print(f" {self.nickname} picked up {item.name}.")
                else:
                    print(f" {item.name} cannot be picked up.")
                return False
        print(f" No such item found here.")
        return False

    # Viewing Inventory
    def view_inventory(self):
        print(f"\n INVENTORY ")
        if not self.inventory:
            print(" Inventory is empty.")
        else:
            for i in self.inventory:
                print(f" {i.name}")

    #Using of Item in Inventory
    def use_item(self, item_name):
        item = None

        for it in self.inventory:
            if it.name.lower() == item_name.lower():
                item = it
                break

        if not item:
            print(" Item not found in inventory.")
            return False
        name = item.name.lower()

        if name == "apple":
            # use apple to increase energy
            if self.current_energy < self.max_energy:
                self.current_energy += 1
                if self.current_energy > self.max_energy:
                    self.current_energy = self.max_energy
                self.inventory.remove(item)
                print(f" {self.nickname} ate an Apple. Energy is now {self.current_energy}/{self.max_energy}")
                return "apple_used"
            else:
                print(" Energy is already full. Apple not used.")
                return False

        elif name in ("pogo stick","pogo"):
            # activate pogo for next race
            self.pogo_active = True
            self.inventory.remove(item)
            print(f" {self.nickname} used the Pogo stick. It will apply for the next race.")
            return "pogo_used"

        elif name in ("binocular","binoculars"):
            # use binocular to inspect directions
            print(" Enter a direction to inspect (current, west, north, east, south):")

            choice = input(" Direction: ").strip().lower()
            self.use_binocular(choice)
            return "binocular_used"
        else:
            print(" This item cannot be used right now.")
            return False

    #Function to create the end result of using binoculars
    def use_binocular(self, choice):

        if choice == "current":
            loc = self.location
            parts = []
            others = [c.nickname for c in loc.creatures if c != self]

            if others:
                parts.append(", ".join(others))

            # indicate doors
            directions = []

            for d in ["west","north","east","south"]:
                target = loc.get_door(d)
                if target:
                    directions.append(f"in the {d} is a {target.name}")
            sentence = ""

            if parts:
                sentence += ", ".join(parts)

            if directions:
                if sentence:
                    sentence += ", and "
                sentence += "; ".join(directions)

            if not sentence:
                sentence = "Nothing notable."
            print(f" {sentence}")
            return

        if choice in ["west","north","east","south"]:
            target = self.location.get_door(choice)
            if not target:
                print(" This direction leads nowhere")
                return
            # brief description
            creatures = ", ".join([c.nickname for c in target.creatures]) if target.creatures else "no creatures"
            items = ", ".join([i.name for i in target.items]) if target.items else "no items"
            print(f" In the {choice}, there seems to be {creatures} and {items}.")
            return
        print(" Invalid binocular direction.")

    # Logic of Pymon challenge
    def challenge(self, opponent):

        if not isinstance(opponent, Pymon):
            funny = random.choice([
                f" The {opponent.nickname} just ignored you.",
                f" The {opponent.nickname} laughed at you.",
                f" The {opponent.nickname} stands still."
            ])
            print(funny)
            return None

        #Checking if pogo stick is active
        if not hasattr(self, "pogo_active"):
            self.pogo_active = False
        if not hasattr(opponent, "pogo_active"):
            opponent.pogo_active = False

        print(f"\n {self.nickname} challenges {opponent.nickname} to a race!")
        dist_you = 100.0
        dist_opp = 100.0
        seconds = 0
        while dist_you > 0 and dist_opp > 0:
            seconds += 1
            # luck factor between 0.2 and 0.5
            luck_you = random.uniform(0.2, 0.5) * (1 if random.choice([True, False]) else -1)
            luck_opp = random.uniform(0.2, 0.5) * (1 if random.choice([True, False]) else -1)
            actual_you = self.speed * (1 + luck_you)
            actual_opp = opponent.speed * (1 + luck_opp)

            # pogo effect
            if self.pogo_active:
                actual_you *= 2

            if opponent.pogo_active:
                actual_opp *= 2

            actual_you = max(actual_you, 0)
            actual_opp = max(actual_opp, 0)
            dist_you -= actual_you
            dist_opp -= actual_opp
            print(f" {self.nickname} hopped {actual_you:.2f} meters. Distance remaining for {self.nickname}: {max(dist_you,0):.2f} meters")
            print(f" {opponent.nickname} hopped {actual_opp:.2f} meters. Distance remaining for {opponent.nickname}: {max(dist_opp,0):.2f} meters\n")
            time.sleep(1)

        # consume pogo sticks used in race
        if self.pogo_active:
            self.pogo_active = False

        # pogo was  removed from inventory when used
        if opponent.pogo_active:
            opponent.pogo_active = False

        ts = datetime.now().strftime("%d/%m/%Y %I:%M%p")

        #If draw
        if dist_you <= 0 and dist_opp <= 0:
            print(" It's a draw!")
            return ("draw", seconds, ts)

        #If win
        elif dist_you <= 0:
            print(f" {self.nickname} reached the finish line first! You win!")

            # capture opponent
            if opponent in opponent.location.creatures:
                opponent.location.creatures.remove(opponent)
            self.pets.append(opponent)
            self.race_record["wins"] += 1
            opponent.race_record["losses"] += 1
            return ("win", seconds, ts)

        #If lose
        else:
            print(f" {opponent.nickname} reached the finish line first! You lose!")
            self.current_energy -= 1
            if self.current_energy < 0:
                self.current_energy = 0
            print(f" {self.nickname}'s energy is now {self.current_energy}/{self.max_energy}")
            if self.current_energy == 0:
                self.relinquish_to_wild()
            return ("lose", seconds, ts)

    # If Pymon energy runs out then it goes into the wild logic
    def relinquish_to_wild(self):

        locations = Records.global_locations if hasattr(Records, "global_locations") else {}
        all_locs = list(locations.values()) if locations else []
        if not all_locs:
            return
        new_loc = random.choice(all_locs)
        try:
            if self in self.location.creatures:
                self.location.remove_creatures(self)
        except Exception:
            pass
        self.set_location(new_loc)
        new_loc.add_creatures(self)


#Class Records
class Records:
    global_locations = {}

    #Constructor
    def __init__(self):
        self.all_locations = {}
        self.all_creatures = []
        self.all_items = []

    #Function to read location file
    def read_locations_file(self, filename):
        rows = []
        if not os.path.exists(filename): raise FileNotFoundError
        with open(filename, newline='') as f:
            reader = csv.DictReader(f)
            headers = [h.strip().lower() for h in reader.fieldnames] if reader.fieldnames else []
            required = ['name','description','west','north','east','south']
            if not set(required).issubset(set(headers)):
                raise InvalidInputFileFormat("locations.csv missing required columns")
            for r in reader:
                rows.append({k.strip().lower(): (v.strip() if v else "") for k,v in r.items()})
        return rows

    #Function to read creatures file
    def read_creatures_file(self, filename):

        rows = []
        if not os.path.exists(filename):
            raise FileNotFoundError
        with open(filename, newline='') as f:
            reader = csv.DictReader(f)
            for r in reader:
                name = r.get("name", "").strip()
                description = r.get("description", "").strip()
                adoptable = r.get("adoptable", "yes").strip().lower() == "yes"
                speed = float(r.get("speed", 5))
                if name:
                    rows.append({
                        "name": name,
                        "description": description,
                        "adoptable": adoptable,
                        "speed": speed
                    })
        return rows

    #Function to read items file
    def read_items_file(self, filename):

        rows = []
        if not os.path.exists(filename): raise FileNotFoundError
        with open(filename, newline='') as f:
            reader = csv.DictReader(f)
            for r in reader:
                name = r.get("name", "").strip()
                pickable = r.get("pickable", "yes").strip().lower() == "yes"
                if name:
                    rows.append({"name": name, "pickable": pickable})
        return rows

    #Function to load the data for the game
    def load_data(self, player_pymon, locations_file=None, creatures_file=None, items_file=None):
        print("\n--- Initializing Game World ---")

        if locations_file and os.path.exists(locations_file):
            try:
                rows = self.read_locations_file(locations_file)
                for r in rows:
                    self.all_locations[r['name']] = Location(r['name'], r['description'])
                for r in rows:
                    loc = self.all_locations[r['name']]
                    for d in ['west','north','east','south']:
                        target = r.get(d)
                        if target and target.lower() != "none" and target in self.all_locations:
                            loc.connect(d, self.all_locations[target])
            except Exception as e:
                print(" Invalid or unreadable locations file. Program cannot continue.")
                sys.exit(1)
        else:
            print(" Invalid or unreadable locations file. Program cannot continue.")
            sys.exit(1)

        # global registry
        Records.global_locations = self.all_locations

        # load creatures list
        created_creatures = []
        if creatures_file and os.path.exists(creatures_file):
            try:
                rows = self.read_creatures_file(creatures_file)
                for r in rows:

                    if r['adoptable']:
                        c = Pymon(r['name'], r['description'], None, speed=r['speed'])
                    else:
                        c = Creature(r['name'], r['description'], False, None)
                    created_creatures.append(c)
            except Exception as e:
                print(" Invalid or unreadable creatures file. Program cannot continue.")
                sys.exit(1)
        else:
            print(" Invalid or unreadable creatures file. Program cannot continue.")
            sys.exit(1)


        # load items
        created_items = []
        if items_file and os.path.exists(items_file):
            try:
                rows = self.read_items_file(items_file)
                for r in rows:
                    created_items.append(Item(r['name'], r['pickable']))
            except Exception as e:
                print(" Invalid or unreadable items file. Program cannot continue.")
                sys.exit(1)
        else:
            print(" Invalid or unreadable items file. Program cannot continue.")
            sys.exit(1)

        # placing creatures randomly across locations
        locs = list(self.all_locations.values())

        for c in created_creatures:
            place = random.choice(locs)
            c.set_location(place)
            place.add_creatures(c)
            self.all_creatures.append(c)

        # placing items randomly (multiple items per location)
        for it in created_items:
            place = random.choice(locs)
            place.add_item(it)
            self.all_items.append(it)

        # player pymon starting location randomized
        start_loc = random.choice(locs)
        player_pymon.set_location(start_loc)
        start_loc.add_creatures(player_pymon)
        self.all_creatures.append(player_pymon)
        print(f"Player's Pymon, {player_pymon.get_nickname()}, placed at {start_loc.get_name()}.")
        print("--- Setup Complete ---")






#Class Operation
class Operation:

    #Constructor
    def __init__(self, player_pymon, record):

        self.record = record
        self.active_pymon = player_pymon
        # stats counters
        self.start_time = datetime.now()
        self.moves = 0
        self.items_collected = 0
        self.items_used = 0
        self.creatures_adopted = 0
        self.challenges_won = 0
        self.challenges_lost = 0
        self.challenges_drawn = 0
        self.race_log_file = "race_stats.txt"
        self.stats_file = "pymon_stats.csv"

    #Logic to select benched pymon after energy and pymon runs out
    def select_benched_pymon(self):

        bench = self.active_pymon.pets

        if not bench:
            print(" No benched Pymon available.")
            return
        print("\n--- BENCHED PYMONS ---")

        for idx, p in enumerate(bench, start=1):
            print(f"{idx}) {p.nickname} - {p.description}")
        choice = input(" Enter number to switch to that Pymon: ").strip()

        if not choice.isdigit():
            print(" Invalid input.")
            return
        idx = int(choice)

        if idx < 1 or idx > len(bench):
            print(" Invalid selection.")
            return
        selected = bench[idx - 1]
        bench[idx - 1] = self.active_pymon
        self.active_pymon = selected
        print(f" You have switched to {selected.nickname}.")

    #Function to log races needed for generating stats and final game stats
    def log_race(self, pymon_name, opponent_name, result, ts):

        self.race_log_file = "race_stats.txt"
        # Normalizing result text
        result_text = result.capitalize()

        # Reading existing content
        lines = []
        if os.path.exists(self.race_log_file):
            with open(self.race_log_file, "r") as f:
                lines = [ln.rstrip("\n") for ln in f.readlines()]

        # Finding or creating section for this Pymon
        header = f'Pymon Nickname: "{pymon_name}"'
        start_index = None
        for i, ln in enumerate(lines):
            if ln.strip() == header:
                start_index = i
                break


        win_count = loss_count = draw_count = 0
        race_count = 0
        section_end = len(lines)

        if start_index is not None:
            # Counting existing races for this Pymon
            for i in range(start_index + 1, len(lines)):
                if lines[i].startswith("Pymon Nickname:"):
                    section_end = i
                    break
                if lines[i].startswith("Race"):
                    race_count += 1
                    if "Win" in lines[i]:
                        win_count += 1
                    elif "Lose" in lines[i]:
                        loss_count += 1
                    elif "Draw" in lines[i]:
                        draw_count += 1

            if section_end - 1 >= 0 and lines[section_end - 1].startswith("Total:"):
                lines.pop(section_end - 1)
        else:

            lines.append(header)
            start_index = len(lines) - 1
            race_count = win_count = loss_count = draw_count = 0
            section_end = len(lines)

        # Adding new race entry
        race_count += 1
        if result_text == "Win":
            win_count += 1
        elif result_text == "Lose":
            loss_count += 1
        elif result_text == "Draw":
            draw_count += 1

        race_line = f'Race {race_count}, {ts} Opponent: "{opponent_name}", {result_text}'
        lines.insert(section_end, race_line)

        # Appending updated total
        total_line = f"Total:  W: {win_count} L: {loss_count} D: {draw_count}"
        lines.insert(section_end + 1, total_line)

        # Rewriting file
        with open(self.race_log_file, "w") as f:
            for ln in lines:
                f.write(ln + "\n")

    #Function to generate stats
    def generate_stats(self):
        end_time = datetime.now()
        duration = (end_time - self.start_time).total_seconds()

        row = [ "Player", self.active_pymon.nickname, str(self.moves), str(self.items_collected),
                str(self.items_used), str(self.creatures_adopted), str(self.challenges_won),
                str(self.challenges_lost), str(self.challenges_drawn),
                self.start_time.strftime("%d/%m/%Y %H:%M"), end_time.strftime("%d/%m/%Y %H:%M"), str(int(duration)) ]
        header = ["Player","Pymon","Moves","ItemsCollected","ItemsUsed","CreaturesAdopted","ChallengesWon","ChallengesLost","ChallengesDrawn","StartTime","EndTime","DurationSeconds"]
        write_header = not os.path.exists(self.stats_file)

        try:
            with open(self.stats_file, "a", newline="") as f:
                writer = csv.writer(f)
                if write_header: writer.writerow(header)
                writer.writerow(row)
            print(" Stats generated and appended to pymon_stats.csv")
        except Exception:
            print(" Failed to write stats file.")

        # displaying summary on screen
        print("\n--- GAME STATS ---")
        print(f"Pymon: {self.active_pymon.nickname}")
        print(f"Moves: {self.moves}")
        print(f"Items collected: {self.items_collected}")
        print(f"Items used: {self.items_used}")
        print(f"Creatures adopted: {self.creatures_adopted}")
        print(f"Challenges - W: {self.challenges_won} L: {self.challenges_lost} D: {self.challenges_drawn}")
        print(f"Start: {self.start_time.strftime('%d/%m/%Y %H:%M')}, End: {end_time.strftime('%d/%m/%Y %H:%M')}")
        print("------------------")

    #Logic to save the game
    def save_game(self, filename="gamesave.csv"):

        try:
            with open(filename, "w", newline="") as f:
                w = csv.writer(f)

                # active pymon
                w.writerow(["ACTIVE_PYMON", self.active_pymon.nickname, self.active_pymon.description, self.active_pymon.current_energy, self.active_pymon.speed, self.active_pymon.get_location().name if self.active_pymon.get_location() else "None"])

                # active inventory
                inv_names = [i.name for i in self.active_pymon.inventory]
                w.writerow(["ACTIVE_INVENTORY"] + inv_names)

                # benched pymons
                bench = self.active_pymon.pets
                for b in bench:
                    inv = [i.name for i in b.inventory]
                    w.writerow(["BENCHED", b.nickname, b.description, b.current_energy, b.speed, b.get_location().name if b.get_location() else "None"] + inv)

                # other creatures (by name and location)
                for c in self.record.all_creatures:
                    if c == self.active_pymon or c in bench: continue
                    locname = c.get_location().name if c.get_location() else "None"
                    typ = "PYMON" if isinstance(c,Pymon) else "CREATURE"
                    w.writerow([typ, c.nickname, c.description, "ADOPTABLE" if getattr(c,"adoptable",False) else "NO", locname])

                # items in locations
                for lname, loc in self.record.all_locations.items():
                    if loc.items:
                        for it in loc.items:
                            w.writerow(["ITEM_AT", lname, it.name, "PICKABLE" if it.pickable else "NOTPICKABLE"])
            print(f" Game saved to {filename}")
        except Exception:
            print(" Failed to save game.")

    #Logic to load saved game
    def load_game(self, filename="gamesave.csv"):
        if not os.path.exists(filename):
            print(" Save file not found.")
            return
        try:
            # clearing current world
            for loc in self.record.all_locations.values():
                loc.creatures = [c for c in loc.creatures if not isinstance(c, Creature) or c == self.active_pymon]  # keep active only if present
                loc.items = []
            self.record.all_creatures = []

            with open(filename, newline="") as f:
                reader = csv.reader(f)
                bench_list = []

                #Adding items back into the game based on their tags
                for row in reader:

                    if not row: continue
                    tag = row[0]

                    if tag == "ACTIVE_PYMON":
                        _, name, desc, energy, speed, locname = row
                        self.active_pymon.nickname = name
                        self.active_pymon.description = desc
                        self.active_pymon.current_energy = int(float(energy))
                        self.active_pymon.speed = float(speed)
                        loc = self.record.all_locations.get(locname)

                        if loc:
                            if self.active_pymon.get_location() and self.active_pymon in self.active_pymon.get_location().creatures:
                                self.active_pymon.get_location().creatures.remove(self.active_pymon)
                            self.active_pymon.set_location(loc)
                            loc.add_creatures(self.active_pymon)

                    elif tag == "ACTIVE_INVENTORY":
                        for itname in row[1:]:
                            if itname:
                                self.active_pymon.inventory.append(Item(itname, True))

                    elif tag == "BENCHED":
                        _, name, desc, energy, speed, locname, *inv = row
                        b = Pymon(name, desc, None, speed=float(speed))
                        b.current_energy = int(float(energy))
                        loc = self.record.all_locations.get(locname)
                        if loc:
                            b.set_location(loc)
                            loc.add_creatures(b)
                        for itn in inv:
                            if itn: b.inventory.append(Item(itn, True))
                        bench_list.append(b)

                    elif tag in ("PYMON","CREATURE"):
                        _, name, desc, adopt, locname = row
                        if tag=="PYMON":
                            c = Pymon(name, desc, None)
                        else:
                            c = Creature(name, desc, False, None)
                        loc = self.record.all_locations.get(locname)
                        if loc:
                            c.set_location(loc); loc.add_creatures(c)
                        self.record.all_creatures.append(c)

                    elif tag == "ITEM_AT":
                        _, lname, itname, pick = row
                        loc = self.record.all_locations.get(lname)
                        if loc:
                            loc.add_item(Item(itname, True if pick=="PICKABLE" else False))
            # attaching bench to active
            self.active_pymon.pets = bench_list
            print(f" Game loaded from {filename}")
        except Exception:
            print(" Failed to load game.")

    #Admin menu
    def admin_menu(self):

        while True:
            print("\nADMIN MENU "
                  "\n1) View stats file"
                  "\n2) Reset stats file"
                  "\n3) View race log"
                  "\n4) Reset race log"
                  "\n5) Add Custom Location"
                  "\n6) Add Custom Creature"
                  "\n7) Randomize Locations "
                  "\n8) Exit admin")
            choice = input(" Enter an option: ").strip()

            if choice == "1":
                if os.path.exists(self.stats_file):
                    with open(self.stats_file) as f: print(f.read())
                else:
                    print(" Stats file not found.")

            elif choice == "2":
                if os.path.exists(self.stats_file):
                    open(self.stats_file,"w").close()
                    print(" Stats file reset.")
                else:
                    print(" Stats file not found.")

            elif choice == "3":
                if os.path.exists(self.race_log_file):
                    with open(self.race_log_file) as f: print(f.read())
                else:
                    print(" Race log not found.")

            elif choice == "4":
                if os.path.exists(self.race_log_file):
                    open(self.race_log_file,"w").close()
                    print(" Race log reset.")
                else:
                    print(" Race log not found.")

            #Logic for adding new location
            elif choice == "5":
                name = input("Enter location name: ").strip()
                desc = input("Enter description: ").strip()
                west = input("Enter west connection (or None): ").strip() or "None"
                north = input("Enter north connection (or None): ").strip() or "None"
                east = input("Enter east connection (or None): ").strip() or "None"
                south = input("Enter south connection (or None): ").strip() or "None"
                with open("locations.csv", "a", newline='') as f:
                    writer = csv.writer(f)
                    writer.writerow([name, desc, west, north, east, south])
                print(f" New location '{name}' added to locations.csv.")

            #Logic for adding new creature
            elif choice == "6":
                name = input("Enter creature name: ").strip()
                desc = input("Enter description: ").strip()
                adoptable = input("Is this creature adoptable (yes/no)? ").strip().lower()
                speed = input("Enter creature speed (default 5): ").strip() or "5"
                with open("creatures.csv", "a", newline='') as f:
                    writer = csv.writer(f)
                    writer.writerow([name, desc, adoptable, speed])
                print(f" New creature '{name}' added to creatures.csv.")

            #Logic for adding new item
            elif choice == "7":
                all_locations = list(self.record.all_locations.values())

                if not all_locations:
                    print(" No locations loaded.")
                    continue

                directions = ["west", "north", "east", "south"]
                opposite = {"west": "east", "east": "west", "north": "south", "south": "north"}

                for loc in all_locations:
                    for d in directions:
                        setattr(loc, d, None)

                pairs = []
                n = len(all_locations)
                for i in range(n):
                    for j in range(i + 1, n):
                        pairs.append((all_locations[i], all_locations[j]))
                random.shuffle(pairs)

                for a, b in pairs:
                    if random.random() > 0.6:
                        continue
                    avail_a = [d for d in directions if getattr(a, d) is None]
                    if not avail_a:
                        continue
                    d_a = random.choice(avail_a)
                    d_b = opposite[d_a]
                    if getattr(b, d_b) is not None:
                        found = False
                        for alt_a in avail_a:
                            alt_b = opposite[alt_a]
                            if getattr(b, alt_b) is None:
                                d_a = alt_a
                                d_b = alt_b
                                found = True
                                break
                        if not found:
                            continue
                    setattr(a, d_a, b.name)
                    setattr(b, d_b, a.name)

                try:
                    with open("locations.csv", "w", newline="") as f:
                        writer = csv.writer(f)
                        writer.writerow(["name", "description", "west", "north", "east", "south"])
                        for loc in all_locations:
                            writer.writerow([
                                loc.name,
                                loc.description,
                                getattr(loc, "west", None) or "None",
                                getattr(loc, "north", None) or "None",
                                getattr(loc, "east", None) or "None",
                                getattr(loc, "south", None) or "None",
                                ])
                    print(" Randomised connections and saved to locations.csv")
                except Exception as e:
                    print(" Failed to write randomized locations to CSV.")



            elif choice == "8":
                print(" Goodbye")
                break
            else:
                print(" Invalid option.")

    #Logic to handle pymons once they return to the wild
    def handle_relinquish(self):

        if self.active_pymon.pets:
            new_active = self.active_pymon.pets.pop(0)
            new_active.inventory.extend(self.active_pymon.inventory)
            self.active_pymon.inventory = []
            print(f" {self.active_pymon.nickname} was replaced by benched Pymon {new_active.nickname}.")
            self.active_pymon = new_active
        else:
            print(" Game over. You have no more Pymon.")
            print(" Goodbye")
            exit()

    #Player Menu
    def run(self):

        print(f" Welcome to Pymon World ")
        print(f" It's just you and your loyal Pymon roaming around to find more Pymons to capture and adopt")
        # records already loaded by caller; ensure global registry set
        Records.global_locations = self.record.all_locations
        print(f" You have started at {self.active_pymon.get_location().name if self.active_pymon.get_location() else 'an unknown location'} ")

        #Main player menu
        while True:
            print(f"\nPlease issue a command to your Pymon "
                  f"\n1) Inspect Pymon "
                  f"\n2) Inspect Current Location "
                  f"\n3) Move "
                  f"\n4) Pick an item "
                  f"\n5) View inventory "
                  f"\n6) Challenge a creature "
                  f"\n7) Generate stats "
                  f"\n8) Save game "
                  f"\n9) Load game "
                  f"\n10) Exit the program "
                  )
            option = input(" Enter a number to choose the option: ").strip()
            if not option.isdigit():
                print(" Invalid input - please enter a number from menu.")
                continue
            option = int(option)

            if option == 1:
                print(f"\n--- Inspect Pymon ---"
                      f"\n1) Inspect current Pymon"
                      f"\n2) List and select a benched Pymon to use")
                sub = input(" Enter a number to choose sub-option: ").strip()
                if sub == "1":
                    self.active_pymon.inspect()
                elif sub == "2":
                    self.select_benched_pymon()
                else:
                    print(" Invalid sub-option.")

            elif option == 2:
                location = self.active_pymon.get_location()
                if location:
                    location.display_details()
                else:
                    print(" Error: Pymon is not currently in any location.")

            elif option == 3:
                direction = input("Move in which direction (west, north, east, south)? ").lower().strip()
                try:
                    moved = self.active_pymon.move(direction)
                    if moved:
                        self.moves += 1
                        # Check energy depletion after movement
                        if self.active_pymon.current_energy <= 0:
                            print(f" {self.active_pymon.nickname} has no energy left and escapes into the wild!")
                            loc = self.active_pymon.get_location()
                            if loc and self.active_pymon in loc.creatures:
                                loc.remove_creatures(self.active_pymon)

                            # Switch to benched Pymon or end game
                            if self.active_pymon.pets:
                                new_active = self.active_pymon.pets.pop(0)
                                new_active.inventory.extend(self.active_pymon.inventory)
                                self.active_pymon.inventory = []
                                self.active_pymon = new_active
                                print(f" You now continue with {new_active.nickname}.")
                            else:
                                print(" No Pymons left. Game over.")
                                self.generate_stats()
                                sys.exit(0)
                except InvalidDirectionException as e:
                    print(f" {e}")

            elif option == 4:
                item_name = input(" Enter item name to pick up: ").strip()
                success = self.active_pymon.pick_item(item_name)
                if success:
                    self.items_collected += 1

            elif option == 5:
                self.active_pymon.view_inventory()
                print("\nDo you want to use an item? (Y/N)")
                ans = input(" Choice: ").strip().lower()
                if ans in ("y","yes"):
                    item_to_use = input(" Enter item name to use: ").strip()
                    res = self.active_pymon.use_item(item_to_use)
                    if res:
                        self.items_used += 1

            elif option == 6:
                loc = self.active_pymon.get_location()
                if not loc:
                    print(" Error: no location.")
                    continue
                print(" Enter creature name to challenge:")
                cname = input(" Creature name: ").strip()
                target = None
                for c in loc.creatures:
                    if c.nickname.lower() == cname.lower() and c != self.active_pymon:
                        target = c; break
                if not target:
                    print(" No such creature in this location.")
                    continue
                result = self.active_pymon.challenge(target)
                if result:
                    rtype, secs, ts = result
                    self.log_race(self.active_pymon.nickname, target.nickname, rtype, ts)
                    if rtype == "win":
                        self.creatures_adopted += 1
                        self.challenges_won += 1
                    elif rtype == "lose":
                        self.challenges_lost += 1
                    elif rtype == "draw":
                        self.challenges_drawn += 1
                if self.active_pymon.current_energy == 0:
                    self.handle_relinquish()

            elif option == 7:
                self.generate_stats()

            elif option == 8:
                fname = input(" Enter save filename (default gamesave.csv): ").strip()
                if not fname: fname = "gamesave.csv"
                self.save_game(fname)

            elif option == 9:
                fname = input(" Enter load filename (default gamesave.csv): ").strip()
                if not fname: fname = "gamesave.csv"
                self.load_game(fname)

            elif option == 10:
                print(" Saving stats before exit...")
                self.generate_stats()
                print(" Goodbye")
                exit()

            else:
                print(" Invalid option. Please try again.")

# Main launch
def main():
    # parsing command-line arguments
    args = sys.argv[1:]
    loc_file = args[0] if len(args) >=1 else None
    creatures_file = args[1] if len(args) >=2 else None
    items_file = args[2] if len(args) >=3 else None

    player_pymon = Pymon('Toromon', 'white and yellow with a square face')
    records = Records()
    try:
        records.load_data(player_pymon, locations_file=loc_file, creatures_file=creatures_file, items_file=items_file)
    except Exception as e:
        print(f" Failed to load data files: {e}")
        sys.exit(1)

    # role selection: player or admin
    print("\nAre you (1) Player or (2) Admin?")
    role = input(" Enter 1 or 2: ").strip()
    ops = Operation(player_pymon, records)
    if role == "2":
        pwd = input(" Enter admin password: ").strip()
        if pwd == "admin":
            ops.admin_menu()
        else:
            print(" Invalid password. Starting as player.")
            ops.run()
    else:
        ops.run()

if __name__ == "__main__":
    main()


