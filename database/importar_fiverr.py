import pandas as pd
from sqlalchemy import create_engine

df = pd.read_excel('Python Gigs on fiverr.xlsx') 

df.columns = [c.replace(' ', '_').lower() for c in df.columns]

usuario = "root"
senha = "08052004"
host = "localhost"
banco = "fiverr_db"

engine = create_engine(f"mysql+mysqlconnector://{usuario}:{senha}@{host}/{banco}")

df.to_sql('gigs', con=engine, if_exists='replace', index=False)

print("Sucesso! Os serviços do Fiverr agora estão no seu MySQL.")