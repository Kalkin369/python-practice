users=[]

def create(user):
    users.append(user)

def read():
    return users

def update(index,new_user):
    users[index] = new_user

def delete(index):
    users.pop(index)

create("Vishnu") 
create("Vaishnavi")
update(1,"Achu")      
delete(0)

print(read())