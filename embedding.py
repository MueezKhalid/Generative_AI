# sentence_transformers library used for embading like text to vectors directly
# util used to compare is these vectors are close to each other or not
from sentence_transformers import SentenceTransformer,util
model = SentenceTransformer('all-MiniLM-L6-v2')


def similarity(a,b):
  return util.cos_sim(model.encode(a),model.encode(b))

print(similarity("i am human", "i am animal"))
print(similarity("cat","dog"))
print(similarity("cat","cow"))

print(similarity("cat","car"))

