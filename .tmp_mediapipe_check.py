import mediapipe as mp
print('file=', getattr(mp, '__file__', None))
print('has_solutions=', hasattr(mp, 'solutions'))
print('solutions_attrs=', [a for a in dir(mp) if 'solutions' in a])
