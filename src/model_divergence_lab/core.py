import re,itertools
from collections import Counter

def tokens(s): return [x for x in re.findall(r"[\wáéíóúüñ]+",s.lower()) if len(x)>2]
def similarity(a,b):
 A,B=set(tokens(a)),set(tokens(b)); return len(A&B)/len(A|B) if A|B else 0
def certainty(text):
 high=len(re.findall(r"\b(certain|clearly|definitely|confirmed|seguro|claramente|definitivamente|confirmado)\b",text.lower()))
 low=len(re.findall(r"\b(may|might|possibly|uncertain|unknown|podría|posiblemente|incierto|desconocido)\b",text.lower()))
 return high-low
def compare(responses):
 names=list(responses); pairs=[]
 for a,b in itertools.combinations(names,2): pairs.append({'left':a,'right':b,'similarity':round(similarity(responses[a],responses[b]),3)})
 freq=Counter()
 for text in responses.values(): freq.update(set(tokens(text)))
 unique={n:sorted(set(tokens(t))-{k for k,v in freq.items() if v>1})[:20] for n,t in responses.items()}
 return {'responses':{n:{'words':len(tokens(t)),'certainty_index':certainty(t)} for n,t in responses.items()},'pairwise':pairs,'distinctive_terms':unique}
