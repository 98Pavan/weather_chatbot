notebook=[]

while True:
    question=input('you:')
    
    if question == quit:
        break
    notebook.append(question)
    print("Notebook now has", len(notebook), "lines:", notebook)