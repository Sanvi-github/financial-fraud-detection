import networkx as nx

def build_fraud_graph(df):

    G = nx.Graph()

    # Create connections between customers and devices
    for _, row in df.iterrows():
        G.add_edge(row['customer_id'], row['device'])

    return G


def detect_suspicious_nodes(G):

    # Find highly connected nodes (possible fraud rings)
    degree_dict = dict(G.degree())

    suspicious = [node for node, degree in degree_dict.items() if degree > 1]

    return suspicious