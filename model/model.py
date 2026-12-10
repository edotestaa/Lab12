import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        self.G = nx.Graph()

    def build_weighted_graph(self, anno: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        self.G.clear()
        rotte = DAO.read_rotta_per_anno(anno)
        for m1,m2,peso in rotte:
            self.G.add_edge(m1,m2,weight=peso)
        return self.G

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        lista_peso = []
        for u,v,peso in self.G.edges(data=True):
            lista_peso.append(peso["weight"])
        return min(lista_peso), max(lista_peso)

    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        minore = 0
        maggiore = 0
        for u,v,peso in self.G.edges(data=True):
            if peso["weight"] < soglia:
                minore +=1
            elif peso["weight"] > soglia:
                maggiore +=1
        return minore, maggiore




    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
