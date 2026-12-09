# after running this command 
# !pip install -q tiktoken sentence-transformers
import tiktoken


# gpt-40  tokenizer
# encoding
enc = tiktoken.get_encoding("o200k_base")
ids = enc.encode("i am human")
print (ids)

# decoding
text = []
for i in ids:
  text.append(enc.decode([i]))
print("TEXT AFTER GPT_4o DECODING: ", text)


# gpt-2  tokenizer
# encoding
gpt_2_enc = tiktoken.get_encoding("gpt2")
gpt_2_ids = gpt_2_enc.encode("i am human")
print (gpt_2_ids)

# decoding
gpt_2_text = []
for i in gpt_2_ids:
  gpt_2_text.append(gpt_2_enc.decode([i]))
print("TEXT AFTER GPT_2 DECODING: ", gpt_2_text)

