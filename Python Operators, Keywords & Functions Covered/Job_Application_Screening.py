Experience = int(input("Enter the Experience :"))
Technical_Score = int(input("Enter the Technical Score :"))

if Experience >=2 and Technical_Score >=70 or Experience >=1 and Technical_Score >=90 :
    print(f"Candidate Status: Shortlisted")
else:
    print(f"Candidate Status: Not Shortlisted")