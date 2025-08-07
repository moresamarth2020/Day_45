#!/usr/bin/env python
# coding: utf-8

# # Python Class and Objects
# - A class is a blueprint or a template for creating objects, providing initial values for state (member variables or attributes), and implementations of behavior (member functions or methods). The user-defined objects are created using the class keyword.
# ## Creating a Class:

# In[22]:


class details:
    Name = "Samarth"
    Age = "22"


# ## Creating an Object:
# Object is the instance of the class used to access the properties of the class Now lets create an object of the class.

# In[23]:


obj1 = details() 


# - Now we can print values:
# - Example:

# In[24]:


class Details:
    name = "Samarth"
    age ="22"
Person = Details()

print(Person.name)
print(Person.age)


# ## self parameter
# - The self parameter is a reference to the current instance of the class, and is used to access variables that belongs to the class.
# - It must be provided as the extra parameter inside the method definition

# In[25]:


class Employe:
    Name = "Samarth"
    Role = "AI Engineer"
    def desc(self):
        print("My Name is", self.Name, "I Am a", self.Role, "In a Company" )

object = Employe()
object.desc()


# In[ ]:





# In[29]:


class Com:
    name = "Sam"
    age = "25"
    def emp(self):
        print("My Name is", self.name, "and my age is", self.age)
obj = Com()
obj.emp()
        


# In[30]:


class MG:
    First = "Samarth"
    Last ="More"
    Age = "45"
    Comp = ("More Groups")
    Exp = "5 years"
    
    def emp(self):
        print("My name is", self.First, self.Last, "My age is", self.Age, "I work in", self.Comp, "from last", self.Exp)
        
obj = MG()
obj.emp()
        


# In[ ]:




