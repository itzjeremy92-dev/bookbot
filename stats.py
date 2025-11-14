def count_words(text):
  return len(text.split())

def count_characters(text):
  char_count = {}
  for char in text.lower():
    if char in char_count:
      char_count[char] += 1
    else:
      char_count[char] = 1
  return char_count

def sort_character_counts(char_count):
  char_count_list = [{"char": char, "num": count} for char, count in char_count.items()]

  def get_count(item):
    return item["num"]

  char_count_list.sort(key=get_count, reverse=True)
  return char_count_list