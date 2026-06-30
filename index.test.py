from rdflib import Graph

g = Graph()

g.parse("https://www.w3.org/People/Berners-Lee/card")

for subj,pred,obj in g:
    if (subj,pred,obj) not in g:
        raise Exception("Il n'y a pas de déclarations dans le graphe !")

print(f'Le graphe à {len(g)} déclarations.')

# Print le graphe en format "turtle"
print(g.serialize(format="turtle"))

"""
from rdflib import Graph, Literal, RDF, URIRef
from rdflib.namespace import FOAF, XSD

g = Graph()

# donna est une node URI qui sera défini comme sujet pour plusieurs triples 
donna = URIRef("https://example.org/donna")

# On va ensuite ajouter des triples avec la méthode add() du store
g.add((donna, RDF.type, FOAF.Person))
g.add((donna, FOAF.nick, Literal("donna", lang="en")))
g.add((donna, FOAF.name, Literal("Donna Fales")))
g.add((donna, FOAF.mbox, URIRef("mailto:donna@example.org")))

# Ajout d'une nouvelle personne
ed = URIRef("http://example.org/edward")

# Ajout de triples pour cette personne
g.add((ed , RDF.type, FOAF.Person))
g.add((ed, FOAF.nick, Literal("ed", datatype=XSD.string)))
g.add((ed, FOAF.name, Literal("Edward Scissorhands")))
g.add((ed, FOAF.mbox, Literal("e.scissorhands@example.org", datatype=XSD.anyURI)))


print("--- Impression des triples raw ---")
for s,p,o in g:
    print((s,p,o))


# Print les mbox pour chaque personne (subjects)
for person in g.subjects(RDF.type, FOAF.Person):
    for mbox in g.objects(person, FOAF.mbox): 
        print(mbox)


g.bind("foaf", FOAF)
print(g.serialize(format='n3'))
"""