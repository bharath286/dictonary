Python 3.12.8 (tags/v3.12.8:2dc476b, Dec  3 2024, 19:30:04) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#dictionary
'''set of keyvalue pairs'''
'set of keyvalue pairs'
'''it is mutable and doesnot allow duplicates'''
'it is mutable and doesnot allow duplicates'
a=
SyntaxError: invalid syntax
a={"name":"Harshini","year":2026,"month":1}
a
{'name': 'Harshini', 'year': 2026, 'month': 1}
type(a)
<class 'dict'>
b={"name","year","month"}
b
{'month', 'name', 'year'}
type(b)
<class 'set'>


#methods
#.key()_returns all the keys in a dict
a.key()
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a.key()
AttributeError: 'dict' object has no attribute 'key'. Did you mean: 'keys'?
a.keys()
dict_keys(['name', 'year', 'month'])
a.values()
dict_values(['Harshini', 2026, 1])
a.items()
dict_items([('name', 'Harshini'), ('year', 2026), ('month', 1)])

#accessing an element (values by keys)
a={"name":"Harshini","city":"mtm","year:"2026}
SyntaxError: ':' expected after dictionary key
a={"name":"Harshini","city":"mtm","year":2026}
a
{'name': 'Harshini', 'city': 'mtm', 'year': 2026}
a[name]
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    a[name]
NameError: name 'name' is not defined
a["name"}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
a["name"]
'Harshini'
a[0]
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    a[0]
KeyError: 0
a["vij"]
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    a["vij"]
KeyError: 'vij'
a["mtm"]
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    a["mtm"]
KeyError: 'mtm'
a["city"]
'mtm'


#update-add or append values into dict
a={"date":23,"day":"fri","year":2026}
a.update({"month":1})
a
{'date': 23, 'day': 'fri', 'year': 2026, 'month': 1}
a.update({"month":1},{"min":2})
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    a.update({"month":1},{"min":2})
TypeError: update expected at most 1 argument, got 2
a.update({"month":1,"min":2})
a
{'date': 23, 'day': 'fri', 'year': 2026, 'month': 1, 'min': 2}

#setdefault-makes a pair default
a={"course":"python"}
a
{'course': 'python'}
a.setdefault("institute","codegnan")
'codegnan'
a
{'course': 'python', 'institute': 'codegnan'}
'''the added pair need not to be in the dictionary format '''
'the added pair need not to be in the dictionary format '

#pop,popitem
'''in pop need to mention key value
in popitem last wiil be choosenand the entire pair will be deleted'''
'in pop need to mention key value\nin popitem last wiil be choosenand the entire pair will be deleted'
a={"date":23,"day":"fri","year":2026}
a
{'date': 23, 'day': 'fri', 'year': 2026}
a.pop()
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0
a.pop("date")
23
a
{'day': 'fri', 'year': 2026}
a.popitem()
('year', 2026)
a
{'day': 'fri'}
a.popitem("day")
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    a.popitem("day")
TypeError: dict.popitem() takes no arguments (1 given)
a
{'day': 'fri'}

#copy
a
{'day': 'fri'}
a=a={"date":23,"day":"fri","year":2026}
a
{'date': 23, 'day': 'fri', 'year': 2026}
a.copy()
{'date': 23, 'day': 'fri', 'year': 2026}
b=a.copy()
a
{'date': 23, 'day': 'fri', 'year': 2026}
b
{'date': 23, 'day': 'fri', 'year': 2026}

#len
a=a={"date":23,"day":"fri","year":2026}
a.len
Traceback (most recent call last):
  File "<pyshell#71>", line 1, in <module>
    a.len
AttributeError: 'dict' object has no attribute 'len'
a={"date":23,"day":"fri","year":2026}
a
{'date': 23, 'day': 'fri', 'year': 2026}
a.len()
Traceback (most recent call last):
  File "<pyshell#74>", line 1, in <module>
    a.len()
AttributeError: 'dict' object has no attribute 'len'
len(a)
3

#count
'''it doesnot have that method as it doesnot allow duplicates'''
'it doesnot have that method as it doesnot allow duplicates'
a={"date":23,"day":"fri","year":2026}
a.count("name")
Traceback (most recent call last):
  File "<pyshell#80>", line 1, in <module>
    a.count("name")
AttributeError: 'dict' object has no attribute 'count'

#clear
a={"date":23,"day":"fri","year":2026}
a
{'date': 23, 'day': 'fri', 'year': 2026}
a.clear()
a
{}


#get
>>> '''method to read values'''
'method to read values'
>>> a={"date":23,"day":"fri","year":2026}
>>> a
{'date': 23, 'day': 'fri', 'year': 2026}
>>> a.get("date")
23
>>> 
>>> #it doesnot aloow duplicates
>>> a={"date":23,"day":"fri","year":2026}
>>> a
{'date': 23, 'day': 'fri', 'year': 2026}
>>> a.update({"date":23})
>>> a
{'date': 23, 'day': 'fri', 'year': 2026}
>>> a={"name":"harshini","course":"python"}
>>> a
{'name': 'harshini', 'course': 'python'}
>>> a={"name":"harshini","course":"python","name":"harshini"}
>>> a
{'name': 'harshini', 'course': 'python'}
>>> a={"name":"harshini","course":"python","name":"harshini"}
>>> a={"name":"harshini","course":"python","name1":"harshini"}
>>> a
{'name': 'harshini', 'course': 'python', 'name1': 'harshini'}
>>> a={"name":"harshini","course":"python","name":"harshini1"}
>>> a
{'name': 'harshini1', 'course': 'python'}
>>> a={"name":"harshini","course":"python","name1":"harshini1"}
>>> a
{'name': 'harshini', 'course': 'python', 'name1': 'harshini1'}
>>> 
>>> #assigning multiple values to a key must be in the list
>>> a={"idno":[1,2,3],"name":["sravani","akshitha","harshini"]}
>>> a
{'idno': [1, 2, 3], 'name': ['sravani', 'akshitha', 'harshini']}
>>> type(a)
<class 'dict'>
>>> a.keys()
dict_keys(['idno', 'name'])
>>> a.values()
dict_values([[1, 2, 3], ['sravani', 'akshitha', 'harshini']])
>>> a.pop("name")
['sravani', 'akshitha', 'harshini']
>>> a
{'idno': [1, 2, 3]}
