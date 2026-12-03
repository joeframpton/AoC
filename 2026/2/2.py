WAYPOINT = "roygbv"

def open_file(path):
    with open(path) as fin:
        input = fin.read().split('\n')
    return [line for line in input if line]

def extend_waypoint(waypoint: str, WAYPOINT:str=WAYPOINT):
  return waypoint + WAYPOINT

def count_steps(sample: str, waypoint: str = WAYPOINT):
  position = 0
  for colour in sample:
    if position == len(waypoint) - 1:
      waypoint = extend_waypoint(waypoint)
    position +=1
    while colour != waypoint[position]:
      if position == len(waypoint) - 1:
        waypoint = extend_waypoint(waypoint)
      position += 1
  
  return position

def count_colours(sample: str, waypoint: str = WAYPOINT) -> dict[str, int]:
  counts_of_colours = {colour: 0 for colour in waypoint}
  for colour in sample:
    counts_of_colours[colour] += 1
  
  return counts_of_colours

def rearrange(sample: str, waypoint:str=WAYPOINT) -> str:
  colours_to_add = waypoint.strip('r')[::-1]
  count_of_colours = count_colours(sample)
  output = ''
  output += 'r' * count_of_colours['r']
  for colour in colours_to_add:
    output += colour * count_of_colours[colour]
  
  return output





sample_1 = "obbvb" #16
sample_2 = "roygbv" #11
sample_3 = "vbgyor" #30
sample_4 = "vvvvvv" #35

print('Count Steps for 1: ', count_steps(sample_1))
print('Count Steps for 2: ', count_steps(sample_2))
print('Count Steps for 3: ', count_steps(sample_3))
print('Count Steps for 4: ', count_steps(sample_4))

sample_5 = "rybryb" #32
sample_6 = "vrvbvg" #33
sample_7 = "groovyyoyo" #55
sample_8 = "roygbvroygbvroygbv" #103

print('Rearranged 5: ', rearrange(sample_5), '\nSteps: ', count_steps(rearrange(sample_5)))
print('Rearranged 5: ', rearrange(sample_6), '\nSteps: ', count_steps(rearrange(sample_6)))
print('Rearranged 5: ', rearrange(sample_7), '\nSteps: ', count_steps(rearrange(sample_7)))
print('Rearranged 5: ', rearrange(sample_8), '\nSteps: ', count_steps(rearrange(sample_8)))



data = open_file("2/2.txt")[0]

print('Count Steps: ', count_steps(data))
print('Further steps: ', count_steps(rearrange(data)))