import json
import os
from box import Box

class manage_file:
    def __init__(self):
        self.filename = "db.json"

    def load(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                return Box(json.load(f))
        raise FileNotFoundError(f"Database file '{self.filename}' not found")
    
    def save(self):
        with open(self.filename, 'w') as f:
            json.dump(self.db, f, indent=2)
    
    
    
class DBM:
    def __init__(self):
        self.mFile = manage_file()
        self.db = self.mFile.load()
        
        self.mRace = m_Race(self)
        self.mClass = m_Class(self)
    
    @property
    def gLevel(self): return self.db.Level
    @property
    def gPB(self): return (self.db.Level - 1) // 4 + 2
    @property
    def gRace(self): return self.db.Race
    @property
    def gSubrace(self): return self.db.Subrace
    @property
    def gClass(self): return self.db.Class
    @property
    def gSubclass(self): return self.db.Subclass



class m_Race:
    def __init__(self, dbm):
        self.dbm = dbm

    
    def Refresh(self):
        pass

class m_Class:
    def __init__(self, dbm):
        self.dbm = dbm
    def Refresh(self):
        pass




        
    

        