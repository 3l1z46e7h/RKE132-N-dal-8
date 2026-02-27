my_list = ['Kevin minion\n', 'Minion Bob\n', 'Stuart minion\n', 'Minion Dave  \n', 'Iron Man  \n', 'Superman  \n', 'Captain Marvel  \n']
def clean_my_list(my_list):
    clean_list = []
    for element in my_list:
        clean_element = element.strip() 
        clean_list.append(clean_element)
    
    return clean_list

 
   
    
       
