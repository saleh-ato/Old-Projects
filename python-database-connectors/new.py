import sqlalchemy as db
engine = db.create_engine('sqlite:///test.db')
connection = engine.connect()
metadata = db.MetaData()
movie = db.Table('movie', metadata, autoload=True, autoload_with=engine)
print(movie.columns.keys())
print(repr(metadata.tables['movie']))
#Equivalent to 'SELECT * FROM movie'
query = db.select([movie])
ResultProxy = connection.execute(query)
ResultSet = ResultProxy.fetchall()
print(ResultSet[:3])#3 first record

