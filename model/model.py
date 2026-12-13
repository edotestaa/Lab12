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

        collegamenti = DAO.read_all_rotte_per_anno(anno)
        self.G.add_weighted_edges_from(collegamenti)



    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        lista_peso= []
        for u,v,peso in self.G.edges(data="weight"):
            lista_peso.append(peso)
        return min(lista_peso),max(lista_peso)



    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        minore = 0
        maggiore = 0
        for u,v,peso in self.G.edges(data="weight"):
            if peso<soglia:
                minore +=1
            elif peso>soglia:
                maggiore +=1
        return minore,maggiore










    """Implementare la parte di ricerca del cammino minimo"""
    def get_cammino_minimo(self, soglia: float):
        archi = []
        for u,v,peso in self.G.edges(data="weight"):
            if peso>soglia:
                archi.append((u,v))

        G_filtrato = self.G.edge_subgraph(archi)

        percorso_migliore = []
        peso_minimo = None

        for partenza in G_filtrato:
            for arrivo in G_filtrato:
                if partenza != arrivo and nx.has_path(G_filtrato, partenza, arrivo):
                    percorso = nx.shortest_path(G_filtrato, source=partenza, target=arrivo, weight="weight")
                    if len(percorso) >= 3:
                        peso_totale = nx.path_weight(G_filtrato, percorso, weight="weight")
                        if peso_minimo is None or peso_totale < peso_minimo:
                            peso_minimo = peso_totale
                            percorso_migliore = percorso

        return percorso_migliore