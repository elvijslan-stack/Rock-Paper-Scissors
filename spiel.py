import random
import math

def spiel_starten():
    print("--- Schere, Stein, Papier (Best of X) ---")
    
    # Rundenanzahl festlegen
    while True:
        try:
            gesamt_runden = int(input("Wie viele Runden maximal (z.B. 3 oder 5)? "))
            if gesamt_runden > 0:
                break
            print("Bitte gib eine Zahl groesser als 0 ein.")
        except ValueError:
            print("Ungueltige Eingabe. Bitte gib eine Zahl ein.")

    # Berechne die benoetigten Siege fuer den Gesamtsieg
    benoetigte_siege = math.ceil(gesamt_runden / 2)
    print(f"Wer zuerst {benoetigte_siege} Siege hat, gewinnt das Match!\n")

    optionen = ["schere", "stein", "papier"]
    spieler_punkte = 0
    computer_punkte = 0

    # Spielschleife läuft, bis jemand die nötigen Siege hat
    while spieler_punkte < benoetigte_siege and computer_punkte < benoetigte_siege:
        print(f"Spielstand: Du {spieler_punkte} : {computer_punkte} Computer")
        user_wahl = input("Waehle Schere, Stein oder Papier: ").lower()
        
        if user_wahl not in optionen:
            print("Ungueltige Eingabe! Diese Runde wird wiederholt.\n")
            continue

        computer_wahl = random.choice(optionen)
        print(f"Computer waehlt: {computer_wahl}")

        if user_wahl == computer_wahl:
            print("Unentschieden in dieser Runde!\n")
        elif (user_wahl == "schere" and computer_wahl == "papier") or \
             (user_wahl == "stein" and computer_wahl == "schere") or \
             (user_wahl == "papier" and computer_wahl == "stein"):
            spieler_punkte += 1
            print("Du gewinnst diese Runde! 🎉\n")
        else:
            computer_punkte += 1
            print("Der Computer gewinnt diese Runde! 🤖\n")

    # Endstand verkuenden
    print("=== ENDSTAND ===")
    print(f"Endergebnis: Du {spieler_punkte} : {computer_punkte} Computer")
    
    if spieler_punkte > computer_punkte:
        print("Gratulation! Du hast das Match gewonnen! 🏆")
    else:
        print("Der Computer hat das Match gewonnen. Viel Glueck beim nächsten Mal!")

if __name__ == "__main__":
    spiel_starten()
