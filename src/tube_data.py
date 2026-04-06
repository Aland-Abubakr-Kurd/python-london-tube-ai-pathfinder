# Author: Aland Abubakr
# GitHub: https://github.com/Aland-Abubakr-Kurd

# Dictionary containing metadata for each station.
# Tracks the lines it belongs to, wheelchair accessibility, national rail links, and grid coordinates.
station_info = {
    # --- CENTRAL LINE ---
    'Epping':         {'lines': ['Central'], 'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (90, 88)},
    'Theydon Bois':   {'lines': ['Central'], 'accessibility': 'none',           'has_rail': False, 'coords': (87, 84)},
    'Debden':         {'lines': ['Central'], 'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (85, 80)},
    'Loughton':       {'lines': ['Central'], 'accessibility': 'none',           'has_rail': False, 'coords': (83, 77)},
    'Buckhurst Hill': {'lines': ['Central'], 'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (78, 67)},
    'Woodford':       {'lines': ['Central'], 'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (76, 49)},
    'South Woodford': {'lines': ['Central'], 'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (76, 38)},
    'Snaresbrook':    {'lines': ['Central'], 'accessibility': 'none',           'has_rail': False, 'coords': (76, 28)},
    'Leytonstone':    {'lines': ['Central'], 'accessibility': 'none',           'has_rail': False, 'coords': (76, 14)},
    'Leyton':         {'lines': ['Central'], 'accessibility': 'none',           'has_rail': False, 'coords': (73, 1 )},

    'Wanstead':      {'lines': ['Central'], 'accessibility': 'none',           'has_rail': False, 'coords': (81, 23)},
    'Redbridge':     {'lines': ['Central'], 'accessibility': 'none',           'has_rail': False, 'coords': (85, 23)},
    'Gants Hill':    {'lines': ['Central'], 'accessibility': 'none',           'has_rail': False, 'coords': (90, 23)},
    'Newbury Park':  {'lines': ['Central'], 'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (92, 27)},
    'Barkingside':   {'lines': ['Central'], 'accessibility': 'none',           'has_rail': False, 'coords': (92, 35)},
    'Fairlop':       {'lines': ['Central'], 'accessibility': 'none',           'has_rail': False, 'coords': (92, 42)},
    'Hainault':      {'lines': ['Central'], 'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (92, 49)},
    'Grange Hill':   {'lines': ['Central'], 'accessibility': 'none',           'has_rail': False, 'coords': (89, 55)},
    'Chigwell':      {'lines': ['Central'], 'accessibility': 'none',           'has_rail': False, 'coords': (85, 55)},
    'Roding Valley': {'lines': ['Central'], 'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (81, 55)},

    # --- PICCADILLY LINE ---
    'Cockfosters':   {'lines': ['Piccadilly'], 'accessibility': 'st_to_platform',          'has_rail': False, 'coords': (11, 86)},
    'Oakwood':       {'lines': ['Piccadilly'], 'accessibility': 'st_to_train',             'has_rail': False, 'coords': (11, 81)},
    'Southgate':     {'lines': ['Piccadilly'], 'accessibility': 'none',                    'has_rail': False, 'coords': (11, 76)},
    'Arnos Grove':   {'lines': ['Piccadilly'], 'accessibility': 'none',                    'has_rail': False, 'coords': (11, 71)},
    'Bounds Green':  {'lines': ['Piccadilly'], 'accessibility': 'none',                    'has_rail': False, 'coords': (11, 65)},
    'Wood Green':    {'lines': ['Piccadilly'], 'accessibility': 'none',                    'has_rail': False, 'coords': (11, 58)},
    'Turnpike Lane': {'lines': ['Piccadilly'], 'accessibility': 'none',                    'has_rail': False, 'coords': (11, 50)},
    'Manor House':   {'lines': ['Piccadilly'], 'accessibility': 'none',                    'has_rail': False, 'coords': (11, 34)},
    'Finsbury Park': {'lines': ['Piccadilly', 'Victoria'], 'accessibility': 'st_to_train', 'has_rail': True,  'coords': (7 , 22)},

    # --- VICTORIA LINE ---
    'Seven Sisters':       {'lines': ['Victoria', 'Weaver'],      'accessibility': 'none',           'has_rail': True,  'coords': (28, 29)},
    'Tottenham Hale':      {'lines': ['Victoria'],                'accessibility': 'st_to_train',    'has_rail': True,  'coords': (34, 29)},
    'Blackhorse Road':     {'lines': ['Victoria', 'Suffragette'], 'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (41, 31)},
    'Walthamstow Central': {'lines': ['Victoria', 'Weaver'],      'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (52, 29)},

    # --- WEAVER ---
    'Cheshunt':        {'lines': ['Weaver'], 'accessibility': 'st_to_platform', 'has_rail': True,  'coords': (42, 93)},
    'Theobalds Grove': {'lines': ['Weaver'], 'accessibility': 'none',           'has_rail': False, 'coords': (38, 85)},
    'Turkey Street':   {'lines': ['Weaver'], 'accessibility': 'none',           'has_rail': False, 'coords': (35, 80)},
    'Southbury':       {'lines': ['Weaver'], 'accessibility': 'none',           'has_rail': False, 'coords': (31, 73)},
    'Edmonton Green':  {'lines': ['Weaver'], 'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (28, 66)},
    'Silver Street':   {'lines': ['Weaver'], 'accessibility': 'none',           'has_rail': False, 'coords': (28, 60)},
    'White Hart Lane': {'lines': ['Weaver'], 'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (28, 54)},
    'Bruce Grove':     {'lines': ['Weaver'], 'accessibility': 'none',           'has_rail': False, 'coords': (28, 48)},

    'Enfield Town':   {'lines': ['Weaver'], 'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (28, 83)},
    'Bush Hill Park': {'lines': ['Weaver'], 'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (28, 76)},

    'Chingford':       {'lines': ['Weaver'], 'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (50, 71)},
    'Highams Park':    {'lines': ['Weaver'], 'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (50, 57)},
    'Wood Street':     {'lines': ['Weaver'], 'accessibility': 'none',           'has_rail': False, 'coords': (50, 44)},
    'St James Street': {'lines': ['Weaver'], 'accessibility': 'none',           'has_rail': False, 'coords': (46, 11)},
    'Clapton':         {'lines': ['Weaver'], 'accessibility': 'none',           'has_rail': False, 'coords': (42, 4 )},

    'Stamford Hill':   {'lines': ['Weaver'], 'accessibility': 'none', 'has_rail': False, 'coords': (28, 23)},
    'Stoke Newington': {'lines': ['Weaver'], 'accessibility': 'none', 'has_rail': False, 'coords': (29, 16)},
    'Rectory Road':    {'lines': ['Weaver'], 'accessibility': 'none', 'has_rail': False, 'coords': (35, 7 )},

    # --- SUFFRAGETTE ---
    'Harringay Green Lanes':    {'lines': ['Suffragette'], 'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (14, 39)},
    'South Tottenham':          {'lines': ['Suffragette'], 'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (34, 39)},
    "Walthamstow Queen's Road": {'lines': ['Suffragette'], 'accessibility': 'st_to_platform', 'has_rail': False, 'coords': (48, 21)},
    'Leyton Midland Road':      {'lines': ['Suffragette'], 'accessibility': 'none',           'has_rail': False, 'coords': (52, 14)},
    'Leytonstone High Road':    {'lines': ['Suffragette'], 'accessibility': 'none',           'has_rail': False, 'coords': (73, 9 )}
}

# Adjacency list representing the network graph.
# Each station contains a list of connections mapping to neighboring stations and the travel cost in minutes.
map_graph = {
    # CENTRAL LINE (RED)
    'Epping': [
        {'neighbor': 'Theydon Bois', 'type': 'tube', 'line': 'Central', 'cost': 2}
    ],
    'Theydon Bois': [
        {'neighbor': 'Epping', 'type': 'tube', 'line': 'Central', 'cost': 2},
        {'neighbor': 'Debden', 'type': 'tube', 'line': 'Central', 'cost': 2}
    ],
    'Debden': [
        {'neighbor': 'Theydon Bois', 'type': 'tube', 'line': 'Central', 'cost': 2},
        {'neighbor': 'Loughton',     'type': 'tube', 'line': 'Central', 'cost': 2}
    ],
    'Loughton': [
        {'neighbor': 'Debden',         'type': 'tube', 'line': 'Central', 'cost': 2},
        {'neighbor': 'Buckhurst Hill', 'type': 'tube', 'line': 'Central', 'cost': 4}
    ],
    'Buckhurst Hill': [
        {'neighbor': 'Loughton', 'type': 'tube', 'line': 'Central', 'cost': 4},
        {'neighbor': 'Woodford', 'type': 'tube', 'line': 'Central', 'cost': 5}
    ],
    'Woodford': [
        {'neighbor': 'Buckhurst Hill', 'type': 'tube', 'line': 'Central', 'cost': 5},
        {'neighbor': 'South Woodford', 'type': 'tube', 'line': 'Central', 'cost': 3},
        {'neighbor': 'Roding Valley',  'type': 'tube', 'line': 'Central', 'cost': 3}
    ],
    'South Woodford': [
        {'neighbor': 'Woodford',    'type': 'tube', 'line': 'Central', 'cost': 3},
        {'neighbor': 'Snaresbrook', 'type': 'tube', 'line': 'Central', 'cost': 3}
    ],
    'Snaresbrook': [
        {'neighbor': 'South Woodford', 'type': 'tube', 'line': 'Central', 'cost': 3},
        {'neighbor': 'Leytonstone',    'type': 'tube', 'line': 'Central', 'cost': 4}
    ],
    'Leytonstone': [
        {'neighbor': 'Snaresbrook',           'type': 'tube', 'line': 'Central', 'cost': 3},
        {'neighbor': 'Wanstead',              'type': 'tube', 'line': 'Central', 'cost': 4},
        {'neighbor': 'Leyton',                'type': 'tube', 'line': 'Central', 'cost': 5},
        {'neighbor': 'Leytonstone High Road', 'type': 'walk', 'line': 'OSI',     'cost': 7}
    ],
    'Leyton': [
        {'neighbor': 'Leytonstone', 'type': 'tube', 'line': 'Central', 'cost': 6}
    ],
    'Wanstead': [
        {'neighbor': 'Leytonstone', 'type': 'tube', 'line': 'Central', 'cost': 2},
        {'neighbor': 'Redbridge',   'type': 'tube', 'line': 'Central', 'cost': 2}
    ],
    'Redbridge': [
        {'neighbor': 'Wanstead',   'type': 'tube', 'line': 'Central', 'cost': 2},
        {'neighbor': 'Gants Hill', 'type': 'tube', 'line': 'Central', 'cost': 2}
    ],
    'Gants Hill': [
        {'neighbor': 'Redbridge',    'type': 'tube', 'line': 'Central', 'cost': 2},
        {'neighbor': 'Newbury Park', 'type': 'tube', 'line': 'Central', 'cost': 2}
    ],
    'Newbury Park': [
        {'neighbor': 'Gants Hill',  'type': 'tube', 'line': 'Central', 'cost': 2},
        {'neighbor': 'Barkingside', 'type': 'tube', 'line': 'Central', 'cost': 2}
    ],
    'Barkingside': [
        {'neighbor': 'Newbury Park', 'type': 'tube', 'line': 'Central', 'cost': 2},
        {'neighbor': 'Fairlop',      'type': 'tube', 'line': 'Central', 'cost': 2}
    ],
    'Fairlop': [
        {'neighbor': 'Barkingside', 'type': 'tube', 'line': 'Central', 'cost': 2},
        {'neighbor': 'Hainault',    'type': 'tube', 'line': 'Central', 'cost': 2}
    ],
    'Hainault': [
        {'neighbor': 'Fairlop',     'type': 'tube', 'line': 'Central', 'cost': 2},
        {'neighbor': 'Grange Hill', 'type': 'tube', 'line': 'Central', 'cost': 2}
    ],
    'Grange Hill': [
        {'neighbor': 'Hainault', 'type': 'tube', 'line': 'Central', 'cost': 2},
        {'neighbor': 'Chigwell', 'type': 'tube', 'line': 'Central', 'cost': 2}
    ],
    'Chigwell': [
        {'neighbor': 'Grange Hill',   'type': 'tube', 'line': 'Central', 'cost': 2},
        {'neighbor': 'Roding Valley', 'type': 'tube', 'line': 'Central', 'cost': 2}
    ],
    'Roding Valley': [
        {'neighbor': 'Chigwell', 'type': 'tube', 'line': 'Central', 'cost': 2},
        {'neighbor': 'Woodford', 'type': 'tube', 'line': 'Central', 'cost': 4}
    ],

    # PICCADILLY LINE (DARK BLUE)
    'Cockfosters': [
        {'neighbor': 'Oakwood', 'type': 'tube', 'line': 'Piccadilly', 'cost': 2}
    ],
    'Oakwood': [
        {'neighbor': 'Cockfosters', 'type': 'tube', 'line': 'Piccadilly', 'cost': 2},
        {'neighbor': 'Southgate',   'type': 'tube', 'line': 'Piccadilly', 'cost': 2}
    ],
    'Southgate': [
        {'neighbor': 'Oakwood',     'type': 'tube', 'line': 'Piccadilly', 'cost': 2},
        {'neighbor': 'Arnos Grove', 'type': 'tube', 'line': 'Piccadilly', 'cost': 2}
    ],
    'Arnos Grove': [
        {'neighbor': 'Southgate',    'type': 'tube', 'line': 'Piccadilly', 'cost': 2},
        {'neighbor': 'Bounds Green', 'type': 'tube', 'line': 'Piccadilly', 'cost': 2}
    ],
    'Bounds Green': [
        {'neighbor': 'Arnos Grove', 'type': 'tube', 'line': 'Piccadilly', 'cost': 2},
        {'neighbor': 'Wood Green',  'type': 'tube', 'line': 'Piccadilly', 'cost': 2}
    ],
    'Wood Green': [
        {'neighbor': 'Bounds Green',  'type': 'tube', 'line': 'Piccadilly', 'cost': 2},
        {'neighbor': 'Turnpike Lane', 'type': 'tube', 'line': 'Piccadilly', 'cost': 2}
    ],
    'Turnpike Lane': [
        {'neighbor': 'Wood Green',  'type': 'tube', 'line': 'Piccadilly', 'cost': 2},
        {'neighbor': 'Manor House', 'type': 'tube', 'line': 'Piccadilly', 'cost': 6}
    ],
    'Manor House': [
        {'neighbor': 'Turnpike Lane',         'type': 'tube', 'line': 'Piccadilly', 'cost': 6},
        {'neighbor': 'Finsbury Park',         'type': 'tube', 'line': 'Piccadilly', 'cost': 5},
        {'neighbor': 'Harringay Green Lanes', 'type': 'walk', 'line': 'OSI',        'cost': 7}
    ],
    'Finsbury Park': [
        {'neighbor': 'Manor House', 'type': 'tube', 'line': 'Piccadilly', 'cost': 5},
        {'neighbor': 'Seven Sisters', 'type': 'tube', 'line': 'Victoria', 'cost': 10}
    ],

    # VICTORIA LINE (LIGHT BLUE)
    'Seven Sisters': [
        {'neighbor': 'Finsbury Park',   'type': 'tube',       'line': 'Victoria', 'cost': 10},
        {'neighbor': 'Tottenham Hale',  'type': 'tube',       'line': 'Victoria', 'cost': 3},
        {'neighbor': 'Bruce Grove',     'type': 'overground', 'line': 'Weaver',   'cost': 6},
        {'neighbor': 'Stamford Hill',   'type': 'overground', 'line': 'Weaver',   'cost': 2},
        {'neighbor': 'South Tottenham', 'type': 'walk',       'line': 'OSI',      'cost': 10}
    ],
    'Tottenham Hale': [
        {'neighbor': 'Seven Sisters',   'type': 'tube', 'line': 'Victoria', 'cost': 3},
        {'neighbor': 'Blackhorse Road', 'type': 'tube', 'line': 'Victoria', 'cost': 3}
    ],
    'Blackhorse Road': [
        {'neighbor': 'Tottenham Hale',           'type': 'tube',       'line': 'Victoria',    'cost': 3},
        {'neighbor': 'Walthamstow Central',      'type': 'tube',       'line': 'Victoria',    'cost': 6},
        {'neighbor': 'South Tottenham',          'type': 'overground', 'line': 'Suffragette', 'cost': 5},
        {'neighbor': "Walthamstow Queen's Road", 'type': 'overground', 'line': 'Suffragette', 'cost': 4}
    ],
    'Walthamstow Central': [
        {'neighbor': 'Blackhorse Road',          'type': 'tube',       'line': 'Victoria', 'cost': 6},
        {'neighbor': 'St James Street',          'type': 'overground', 'line': 'Weaver',   'cost': 6},
        {'neighbor': 'Wood Street',              'type': 'overground', 'line': 'Weaver',   'cost': 6},
        {'neighbor': "Walthamstow Queen's Road", 'type': 'walk',       'line': 'OSI',      'cost': 5}
    ],

    # WEAVER LINE (MAGENTA OVERGROUND)
    'Cheshunt': [
        {'neighbor': 'Theobalds Grove', 'type': 'overground', 'line': 'Weaver', 'cost': 3}
    ],
    'Theobalds Grove': [
        {'neighbor': 'Cheshunt',      'type': 'overground', 'line': 'Weaver', 'cost': 3},
        {'neighbor': 'Turkey Street', 'type': 'overground', 'line': 'Weaver', 'cost': 3}
    ],
    'Turkey Street': [
        {'neighbor': 'Theobalds Grove', 'type': 'overground', 'line': 'Weaver', 'cost': 3},
        {'neighbor': 'Southbury',       'type': 'overground', 'line': 'Weaver', 'cost': 3}
    ],
    'Southbury': [
        {'neighbor': 'Turkey Street',  'type': 'overground', 'line': 'Weaver', 'cost': 3},
        {'neighbor': 'Edmonton Green', 'type': 'overground', 'line': 'Weaver', 'cost': 3}
    ],
    'Enfield Town': [
        {'neighbor': 'Bush Hill Park', 'type': 'overground', 'line': 'Weaver', 'cost': 3}
    ],
    'Bush Hill Park': [
        {'neighbor': 'Enfield Town',   'type': 'overground', 'line': 'Weaver', 'cost': 3},
        {'neighbor': 'Edmonton Green', 'type': 'overground', 'line': 'Weaver', 'cost': 3}
    ],
    'Edmonton Green': [
        {'neighbor': 'Southbury',      'type': 'overground', 'line': 'Weaver', 'cost': 3},
        {'neighbor': 'Bush Hill Park', 'type': 'overground', 'line': 'Weaver', 'cost': 3},
        {'neighbor': 'Silver Street',  'type': 'overground', 'line': 'Weaver', 'cost': 2}
    ],
    'Silver Street': [
        {'neighbor': 'Edmonton Green',  'type': 'overground', 'line': 'Weaver', 'cost': 2},
        {'neighbor': 'White Hart Lane', 'type': 'overground', 'line': 'Weaver', 'cost': 2}
    ],
    'White Hart Lane': [
        {'neighbor': 'Silver Street', 'type': 'overground', 'line': 'Weaver', 'cost': 2},
        {'neighbor': 'Bruce Grove',   'type': 'overground', 'line': 'Weaver', 'cost': 2}
    ],
    'Bruce Grove': [
        {'neighbor': 'White Hart Lane', 'type': 'overground', 'line': 'Weaver', 'cost': 2},
        {'neighbor': 'Seven Sisters',   'type': 'overground', 'line': 'Weaver', 'cost': 6}
    ],
    'Stamford Hill': [
        {'neighbor': 'Seven Sisters',   'type': 'overground', 'line': 'Weaver', 'cost': 2},
        {'neighbor': 'Stoke Newington', 'type': 'overground', 'line': 'Weaver', 'cost': 2}
    ],
    'Stoke Newington': [
        {'neighbor': 'Stamford Hill', 'type': 'overground', 'line': 'Weaver', 'cost': 2},
        {'neighbor': 'Rectory Road',  'type': 'overground', 'line': 'Weaver', 'cost': 3}
    ],
    'Rectory Road': [
        {'neighbor': 'Stoke Newington', 'type': 'overground', 'line': 'Weaver', 'cost': 3}
    ],
    'Chingford': [
        {'neighbor': 'Highams Park', 'type': 'overground', 'line': 'Weaver', 'cost': 3}
    ],
    'Highams Park': [
        {'neighbor': 'Chingford',   'type': 'overground', 'line': 'Weaver', 'cost': 3},
        {'neighbor': 'Wood Street', 'type': 'overground', 'line': 'Weaver', 'cost': 3}
    ],
    'Wood Street': [
        {'neighbor': 'Highams Park',        'type': 'overground', 'line': 'Weaver', 'cost': 3},
        {'neighbor': 'Walthamstow Central', 'type': 'overground', 'line': 'Weaver', 'cost': 6}
    ],
    'St James Street': [
        {'neighbor': 'Walthamstow Central', 'type': 'overground', 'line': 'Weaver', 'cost': 6},
        {'neighbor': 'Clapton',             'type': 'overground', 'line': 'Weaver', 'cost': 3}
    ],
    'Clapton': [
        {'neighbor': 'St James Street', 'type': 'overground', 'line': 'Weaver', 'cost': 3}
    ],

    # SUFFRAGETTE LINE (GREEN OVERGROUND)
    'Harringay Green Lanes': [
        {'neighbor': 'Manor House',     'type': 'walk',       'line': 'OSI', 'cost': 7},
        {'neighbor': 'South Tottenham', 'type': 'overground', 'line': 'Suffragette', 'cost': 9}
    ],
    'South Tottenham': [
        {'neighbor': 'Harringay Green Lanes', 'type': 'overground', 'line': 'Suffragette', 'cost': 9},
        {'neighbor': 'Seven Sisters',         'type': 'walk',       'line': 'OSI', 'cost': 10},
        {'neighbor': 'Blackhorse Road',       'type': 'overground', 'line': 'Suffragette', 'cost': 5}
    ],
    "Walthamstow Queen's Road": [
        {'neighbor': 'Blackhorse Road',     'type': 'overground', 'line': 'Suffragette', 'cost': 4},
        {'neighbor': 'Walthamstow Central', 'type': 'walk',       'line': 'OSI', 'cost': 5},
        {'neighbor': 'Leyton Midland Road', 'type': 'overground', 'line': 'Suffragette', 'cost': 3}
    ],
    'Leyton Midland Road': [
        {'neighbor': "Walthamstow Queen's Road", 'type': 'overground', 'line': 'Suffragette', 'cost': 3},
        {'neighbor': 'Leytonstone High Road',    'type': 'overground', 'line': 'Suffragette', 'cost': 6}
    ],
    'Leytonstone High Road': [
        {'neighbor': 'Leyton Midland Road', 'type': 'overground', 'line': 'Suffragette', 'cost': 6},
        {'neighbor': 'Leytonstone',         'type': 'walk',       'line': 'OSI',         'cost': 7},
    ],
}