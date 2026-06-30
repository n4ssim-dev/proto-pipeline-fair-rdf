from rdflib import Graph

g = Graph()

g.parse("http://www.w3.org/People/Berners-Lee/card")

print(g.serialize(format="n3"))