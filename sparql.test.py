from rdflib import Graph, Literal, RDF, URIRef
from rdflib.namespace import FOAF, XSD

g = Graph().parse("http://www.w3.org/People/Berners-Lee/card")

# Requête la data dans g en SparQL
# Cette query retourne le 'name' de toutes les instances(sujets/objets) Person
q= """
    PREFIX foaf: <http://xmlns.com/foaf/0.1/>

    SELECT ?name
    WHERE {
        ?p rdf:type foaf:Person .
        ?p foaf:name ?name .
    }
"""

# Applique la query au graph
for r in g.query(q):
    print(r["name"])

