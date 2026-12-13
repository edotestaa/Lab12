from mysql.connector import cursor

from database.DB_connect import DBConnect
from model.magazzino import Magazzino

"""
    Implementare tutte le funzioni necessarie a interrogare il database.
    """

class DAO:
        @staticmethod
        def read_all_magazzinii():
            conn = DBConnect.get_connection()
            cursor = conn.cursor(dictionary=True)
            query = "SELECT * FROM magazzino"
            cursor.execute(query)
            result= []
            for row in cursor:
                magazzino = Magazzino(**row)
                result.append(magazzino)
            return result


        @staticmethod
        def read_all_rotte_per_anno(anno):
            conn = DBConnect.get_connection()
            cursor = conn.cursor(dictionary=True)
            query = """SELECT DISTINCT m1.id AS id1, m1.nome AS nome1, m1.citta AS cit1, m1.superficie AS sup1, m1.capienza AS cap1, m1.attivo AS att1,
                    m2.id AS id2, m2.nome AS nome2, m2.citta AS cit2, m2.superficie AS sup2, m2.capienza AS cap2, m2.attivo AS att2, r.distanza, r.tipo_strada
                    FROM rotta r, magazzino m1, magazzino m2
                    WHERE r.id_magazzino1 = m1.id AND r.id_magazzino2 = m2.id AND r.id_magazzino1 <> r.id_magazzino2 AND r.anno <= %s """

            cursor.execute(query, (anno,))
            result = []
            for row in cursor:
                m1 = Magazzino(row["id1"], row["nome1"], row["cit1"], row["sup1"], row["cap1"], row["att1"])
                m2 =Magazzino(row["id2"], row["nome2"], row["cit2"], row["sup2"], row["cap2"], row["att2"])

                if row["tipo_strada"] == "sterrata":
                    fattore = float(row["distanza"])* 2
                elif row["tipo_strada"] == "statale":
                    fattore = float(row["distanza"])* 1.5
                else:
                    fattore = float(row["distanza"])
                result.append((m1,m2,fattore))
            return result


