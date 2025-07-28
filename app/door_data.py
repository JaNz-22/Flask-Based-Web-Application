# Mapping of floor numbers to SVG map files and titles
floor_map_files = {
    '1': {'file': '1st_Floor_Asti.svg', 'title': '1st Floor'},
    '2': {'file': '2nd_Floor_Asti.svg', 'title': '2nd Floor'},
    '3': {'file': '3rd_Floor_Asti.svg', 'title': '3rd Floor'},
    '4': {'file': '4th_floor_NEC.svg', 'title': '4th Floor'},
}

# Mapping of floor numbers to door IDs
doors_per_floor = {
    '1': [],
    '2': [],
    '3': [],
    '4': [],
}

# Current simulated door statuses
door_statuses = {
    "room_1": "open", "room_2": "closed", "room_3": "locked",
    "Training_room_door_1": "open", "Training_room_door_2": "closed",
    "Back_lobby_door": "alert", "Conference_room": "open",
    "Pantry": "closed", "KMD_room_1": "locked", "KMD_room_2": "open",
    "KMD_LIB_door": "closed", "Auditor": "locked", "Auditor_door_2": "open",
    "Fad_room_1": "closed", "Fad_room_2": "locked", "Fad_room_3": "open",
    "FAD_door_1": "closed", "Front_Lobby_Door": "locked",
    "Door201": "open", "Door202": "closed", "Door203": "locked", "Door204": "alert",
    "RDDConferenceRoomDoor": "open", "RDDStaffAreaDoor1": "closed", "RDDStaffAreaDoor2": "locked",
    "RDDChiefDoor1": "open", "RDDStaffAreaDoor3": "closed", "DivAsDoor": "locked", "RDDEntranceDoor1": "open",
    "RDDStaffAreaDoor4": "closed", "ODBoardRmDoor": "locked", "ODAreaDoor": "open", "ODRecordPantryDoor": "closed",
    "DirectorsOfficeDoor": "locked", "2fCRdoor1": "open", "2fCRdoor2": "closed", "ESGLabDoor": "locked",
    "SSEDstorageDoor": "open", "PMdoor1": "closed", "PMdoor2": "locked", "SSedRecordDoor": "open",
    "SSEDConferenceRoomDoor": "closed", "SSEDDivaRoom": "locked", "SSEDChiefDoor1": "open",
    "SSedChieftoESGstaffdoor": "closed", "ESGStaffRoomDoor": "locked", "TLOAreaDoor1": "open",
    "TLOAreaDoor2": "closed", "PedroDoor": "alert",
    "Door305": "open", "Door301": "closed", "Door302": "locked", "Door303": "open",
    "RoofAccessDoor": "closed", "CSDComLab1Dr-1": "locked", "CSDComLab1Dr-2": "open",
    "CSDComLab2Dr-1": "closed", "CSDComLab2Dr-2": "locked", "CSDComLab2Dr-3": "open",
    "CSDChiefDoor": "closed", "Door304": "locked", "path59-0-5": "open", "3FCDCdoor-2": "closed",
    "CSDConferrenceRoomDoor": "locked", "3FCDCdoor": "open",
    "ASTI_405": "closed", "ASTI_406": "locked", "ASTI_409": "open"
}