domains = ['www.google.com', 
          'openai.com', 
          'localhost', 
          'WWW.DATAWITHBARAA.COM']

cleaned = [
    d.lower().replace('www.', '')   # data transformatoin
    for d in domains                # for loop
    if '.' in d                     # filter
]

print(cleaned)
