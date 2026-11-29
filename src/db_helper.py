from boten_anno.api import AnnoAPI
from boten_anno.db import AnnoDB

def main():
    api = AnnoAPI()

    with api.app_context():
        api.config["IS_DB_HELPER"] = True
        db = AnnoDB(api)
        db.create_tables_with_confirm()

if __name__ == "__main__":
    main()

