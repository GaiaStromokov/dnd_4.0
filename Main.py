from dbm import DBM

def startup():
    try:
        dbm = DBM()
        print("Loaded successfully")
    except FileNotFoundError as e:
        print(f"Error: {e}")
        exit(1)
    
    return dbm


def main():
    dbm = startup()
    print(dbm.db)
    
    

if __name__ == '__main__':
    main()