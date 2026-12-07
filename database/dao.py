from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_stazione():
        cnx = DBConnect.get_connection()
        stazioni = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        try:
            query="SELECT * FROM stazione"
            cursor.execute(query)

            for row in cursor:
                s=Stazione(row['id'],row['nome'],row['localita'],row['altitudine'],row['binari'],row['attiva'])
                stazioni.append(s)
        except Exception as e:
            print(f"Errore durante la query get_stazione: {e}")
            stazioni = None
        finally:
            cursor.close()
            cnx.close()

        return stazioni
    @staticmethod
    def get_tratta():
        cnx = DBConnect.get_connection()
        tratte = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        try:
            query = "SELECT * FROM tratta"
            cursor.execute(query)

            for row in cursor:
                t = Tratta(row['id'], row['id_stazione1'], row['id_stazione2'], row['distanza'], row['tipo'], row['durata'], row['anno'])
                tratte.append(t)
        except Exception as e:
            print(f"Errore durante la query get_stazione: {e}")
            tratte = None
        finally:
            cursor.close()
            cnx.close()

        return tratte







