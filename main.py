import sys
from stats import count_words
from stats import count_characters
from stats import sort_character_counts

def get_book_text(path_to_file):
  with open(path_to_file, encoding="utf-8") as f:
    return f.read()

def main():
  if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

  book_path = sys.argv[1]
  book_text = get_book_text(book_path)
  num_words = count_words(book_text)
  char_count = count_characters(book_text)
  sorted_char_count = sort_character_counts(char_count)
  print("============ BOOKBOT ============")
  print(f"Analyzing book found at '{book_path}'...")
  print("----------- Word Count ----------")
  print(f"Found {num_words} total words")
  print("--------- Character Count -------")
  for item in sorted_char_count:
    char = item["char"]
    count = item["num"]
    if char.isalpha():
      print(f"{char}: {count}")
  print("============= END ===============")

if __name__ == "__main__":
  main()