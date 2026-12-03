def open_file(path):
    with open(path) as fin:
        input = fin.read().split('\n')
    return [line for line in input if line]

def count_iterations(values: list) -> dict:
  if not values:
    return {}
  count = dict()
  for val in values:
    if val in count:
      count[val] += 1
    else:
      count[val] = 1
  return count

# To find most common, most_common=True, otherwise will return least common
def find_commonality(count: dict[int,int], amount= 3, most_common=True) -> list[int]:
  if not count:
      return []
  top_keys = list()
  top_values = sorted(count.values(), reverse=most_common)[:amount]
  print(top_values)
  for key, values in count.items():
    if values in top_values:
      top_keys.append(key)
  return top_keys

sample = "57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76"
sample = sample.split(',')
sample = [int(no) for no in sample]

raw_data = open_file("1/1.txt")
data=[int(num) for num in raw_data]


sample_count = count_iterations(sample)
sample_most_common = find_commonality(sample_count, most_common=False)
sample_multiplied = 1
for num in sample_most_common:
  sample_multiplied *= num

print(sample_multiplied)


count = count_iterations(data)
most_common = find_commonality(count, most_common=False)
multiplied = 1
for num in most_common:
  multiplied *= num

print(multiplied)