from File_Manager.get_path import get_path
import sys
import json
from box import Box
from colorist import red, green

def Load_Json(folder_path, filename):
    file_path = get_path(folder_path, f'{filename}.json')
    try:
        with open(file_path, 'r') as f: 
            return Box(json.load(f))
    except (FileNotFoundError, json.JSONDecodeError) as e:
        red(f"[load_json_data] - (Can't load file path) {file_path}: {e}")
        sys.exit(1)
        
        
def dTemplate():
    return {
        "Speed": {"Walk": 0, "Climb": 0, "Swim": 0, "Fly": 0, "Burrow": 0},
        "Vision": {"Dark": 0, "Blind": 0, "Tremor": 0, "Tru": 0},
        "Prof": {"Skill": [], "Weapon": [], "Armor": [], "Tool": [], "Lang": []},
        "Combat": {"Initiative": 0, "HP": 0, "HD": 0},
        "Features": []
    }

def Load_Race_data(self, Race, Subrace):
    
    place = f"dist/Class_Json/{Race}"
    rData = Load_Json(place, "Base")
    if Subrace in ["", "Empty"]:
        srData = dTemplate()
    else: srData = Load_Json(place, Subrace.replace("_", " "))
    
    for idx, val in rData.Speed:
        rData.Speed += 
    
    
    path = f"dist/Class_Json/{self._Class}"
    file = "Base" if Type == "Class" else self._Subclass
    if Type == "Subclass" and self._Subclass in ["", "Empty"]:
        return dsTemplate()
    data = ClassData(**q.Load_Json(path, file)).model_dump()
    data["Features"] = [{k: v for k, v in f.items() if v is not None} for f in data.get("Features", [])]
    return data