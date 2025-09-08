from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.models import Base


class DB():
    def __init__(self, db_path, db_type):
        self.engine = None
        self.session = None
        self.init_db(db_path, db_type)
        self.init_models()
        self.init_session()

    def init_db(self, db_path, db_type):
        engine_str = self.__get_engine_str(db_path, db_type)
        print(f'Engine string: {engine_str}')

        #engine_path = Config['database']['engine_path']
        #print(engine_path)

        self.engine = create_engine(engine_str, echo=True)
    
    def init_models(self):
        Base.metadata.create_all(self.engine)

    def init_session(self):
        self.session = Session(self.engine)     

    def get_session(self):
        return self.session
    
    def __get_engine_str(self, db_path, db_type):
        return f'{db_type}://{db_path}'

