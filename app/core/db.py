from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.models import Base


class DB():
    def __init__(self, db_path, db_type):
        self.engine = None
        self.__init_db(db_path, db_type)
        self.__init_models()
        # self.init_session()

    def __init_db(self, db_path, db_type):
        engine_str = self.__get_engine_str(db_path, db_type)
        print(f'Engine string: {engine_str}')

        #engine_path = Config['database']['engine_path']
        #print(engine_path)

        self.engine = create_engine(engine_str, echo=True)
    
    def __init_models(self):
        Base.metadata.create_all(self.engine)

    def __init_session(self, huh):
        print(huh)
        print("Creating session")
        return Session(self.engine)     

    def get_session(self):
        session = self.__init_session(self)
        return session
    
    def close_session(self, session):
        print("Closing session")
        session.close()
    
    def __get_engine_str(self, db_path, db_type):
        return f'{db_type}://{db_path}'

