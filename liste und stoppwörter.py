def slice_to_stopword(liste, stoppwort):
    
    result = []
    
    for wort in liste:
        if wort == stoppwort:
            break
        result.append(wort)
    
    return result


# Testbeispiel
l_input = ['the', 'cat', 'sits', 'on', 'the', 'bench']

print(slice_to_stopword(l_input, 'on'))