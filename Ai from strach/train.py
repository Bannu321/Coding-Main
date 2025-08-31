with open('input.txt', 'r',encoding='utf-8') as f:
    text = f.read()
# print(len(text))
# print(text[:1000])

chars = sorted(list(set(text)))

# vocab_size = len(chars)
# print(''.join(chars))
# print(vocab_size)

# encoder and decoder

# creates a maping from characters to integers
stoi = { ch:i for i,ch in enumerate(chars)}
itos = { i:ch for i,ch in enumerate(chars)}

# encoder : takes a string, output a list of integers
encode = lambda s: [stoi[c] for c in s]
# encoder : takes a list of integers, output a string
decode = lambda l: ''.join([itos[i] for i in l])


# print(encode("hii  !"))
# print(decode(encode("hii  !")))

