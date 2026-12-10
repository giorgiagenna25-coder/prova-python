# Scrivete qui la vostra soluzione, NON CREATE UN NUOVO PROGETTO
# ATTENZIONE: se create un nuovo progetto il vostro compito non sara'
#             raccolto correttamente e dovrete tornare all'appello successivo
#
# ATTENZIONE: su Win 10 (tastiera italiana) i caratteri speciali (es. { ) vanno
#             scritti ad esempio con ALTgr+Ã¨ (caso di [ ) e NON CTRL-ALT-Ã¨
#
# ATTENZIONE: su macOS vanno usati CRTL-C e CTRL-V per il copia incolla
#                       nella macchina virtuale e NON command-C command-V
#
# se la vostra tastiera Ã¨ guasta potete fare copia/incolla anche con il mouse
# e per i caratteri speciali potete copiare da questi caratteri  [  ]  {  }  <  >

file = open("presenze.txt", "r", encoding="utf-8")
for i in file:
    print(i, end='')
file.close()


#if g1_p1 > g1_p2 and g1_p1 < g2_p2:
#   allora si sono incontrati
#elif g1_p1 < g1_p2 and g2_p1 > g1_p2:
#   allora si sono incontrati
#else:
#   non si sono incontrati