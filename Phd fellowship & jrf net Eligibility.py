MA_maeks = float(input("enter your MA marks"))
Net_result = input(("enter your net result (yes or no)").lower().strip())
has_project = (input("enter your project (yes or no)") .lower().strip())


print("\nPhd fellowship & jrf net Eligibility" )
if MA_maeks>= 60 and Net_result == "yes" and has_project == "yes":
    print("Top candidate:Eligible for both forign phd and indian JRF")
elif MA_maeks >= 60 and Net_result == "yes" or(has_project == "no"):
    print("Stron candidate: Eligible for apply abd keep building")
else:
    print("keep preparing: focus on scoring 60%+ and completing your project")    