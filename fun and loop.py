#!/usr/bin/env python
# coding: utf-8

# In[1]:


print("Hello")


# In[1]:


def outer_func(who):
    def inner_func():
        print(f"Hello,{who}")
    inner_func()
name=input("enter  the value")
outer_func(name)


# In[1]:


def outer_func(who):
    def inner_func():
        print(f"from inner function hello, {who}")
        print(f"Hello, {who}")
    inner_func()
    print("From outer function")

name = input("enter the value: ")
outer_func(name)


# In[2]:


S = "global string"  # Global variable

def func1():
    s = "python program"  # Enclosing (local to func1) variable

    def func2():
        s = "program with python"  # Local to func2
        print("Inside func2:", s)

    func2()
    print("Inside func1:", s)

def fun(x):
    print("Inside fun, argument passed:", x)
    print("Inside fun, global S:", S)

# Calling the functions
func1()
fun(3)
print("Outside functions, global S:", S)


# In[5]:


def unpack_values(packed_tuple):
    a, b, c = packed_tuple
    print("unpacked values", a, b, c)

packed_tuple = (10, 20, 30)
unpack_values(packed_tuple)


# In[ ]:




