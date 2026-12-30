peti = {"pizza", "alma", "rántott hús", "palacsinta", "spenót"}
kriszti = {"pizza", "palacsinta", "saláta", "banán"}

kozos = peti & kriszti
csak_peti = peti - kriszti
csak_egyik = peti ^ kriszti

print("Közös ételek száma:", len(kozos))
print("Közös ételek:", ", ".join(sorted(kozos)))
print("Csak Peti szereti:", ", ".join(sorted(csak_peti)))
print("Csak egyikük szereti:", ", ".join(sorted(csak_egyik)))
