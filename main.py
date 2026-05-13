#!/usr/bin/env python3
import secrets, string, argparse, pyperclip

def gerar(length, upper, digits, symbols):
    pool = string.ascii_lowercase
    if upper:   pool += string.ascii_uppercase
    if digits:  pool += string.digits
    if symbols: pool += "!@#$%^&*()-_=+[]{}|;:,.<>?"
    return "".join(secrets.choice(pool) for _ in range(length))

def strength(pw):
    s = sum([any(c.islower() for c in pw), any(c.isupper() for c in pw),
             any(c.isdigit() for c in pw), any(not c.isalnum() for c in pw)])
    return ["Fraca","Fraca","Média","Forte","Muito forte"][s]

parser = argparse.ArgumentParser(description="Gerador de senhas seguras")
parser.add_argument("-l","--length",  type=int, default=16)
parser.add_argument("-n","--count",   type=int, default=5)
parser.add_argument("--no-upper",     action="store_true")
parser.add_argument("--no-digits",    action="store_true")
parser.add_argument("--no-symbols",   action="store_true")
args = parser.parse_args()

print(f"\n{'Senha':35} Força")
print("-"*50)
for _ in range(args.count):
    pw = gerar(args.length, not args.no_upper, not args.no_digits, not args.no_symbols)
    print(f"{pw:35} {strength(pw)}")
print()
try:
    pyperclip.copy(pw)
    print("Última senha copiada para a área de transferência.")
except: pass
