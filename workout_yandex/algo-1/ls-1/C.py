add_phone = input()
phone_1 = input()
phone_2 = input()
phone_3 = input()
phones = [add_phone, phone_1, phone_2, phone_3]

mod_phones = []
for j in range(4):
    new_phone = []
    for i in range(len(phones[j])):
        if 48 <= ord(phones[j][i]) <= 57:
            new_phone.append(phones[j][i])
    if len(new_phone) == 7:
        mod_phones.append("7495" + "".join(new_phone))
    else:
        mod_phones.append("".join(new_phone))

for i in range(1, 4):
    if mod_phones[0][1:] == mod_phones[i][1:]:
        print("YES")
    else:
        print("NO")

