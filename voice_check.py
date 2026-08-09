import pyttsx3
engine = pyttsx3.init()
voices = engine.getProperty('voices')
print(len(voices))
for i, v in enumerate(voices):
    print('VOICE', i)
    print('id:', v.id)
    print('name:', v.name)
    print('langs:', getattr(v, 'languages', None))
    print('gender:', getattr(v, 'gender', None))
    print('age:', getattr(v, 'age', None))
    print('---')
