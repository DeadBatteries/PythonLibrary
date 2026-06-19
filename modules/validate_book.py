from datetime import datetime

def validate(nome, autor, genero, data_lancamento, quantidade_estoque):

    if nome == "":
        print("Invalid Name")
        return False
    
    if autor == "":
        print("Invalid Author")
        return False
        
    if genero == "":
        print("Invalid Gender")
        return False

    if data_lancamento == "":

        print("Invalid Launch_Date")
        return False
    
    if data_lancamento <= 0:

        print("Invalid Launch_Date")
        return False

    
    if data_lancamento > datetime.now().year:

        print("Invalid Launch Date (Book from the future?)")
        return False
    
    if quantidade_estoque < 0:
        print("Invalid Quantity")
        return False

    return True
