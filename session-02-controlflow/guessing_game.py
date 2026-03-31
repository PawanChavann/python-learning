guess_word = "kimi"
guess = ""
guess_count = 0
guess_limit = 3
out_of_guess = False
print("Who won the japanese grand prix 2026")

while guess != guess_word and not(out_of_guess):
    if guess_count<guess_limit:
        guess = input("Take a guess!")
        guess_count += 1
    else:
        out_of_guess = True

if out_of_guess:
    print("Opps! You lost.")
else:
    print("You win!")
