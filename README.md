Name: Harilal Trikamji Kwabena Thanki
Cohort: Cohort D
Brief: Trotro Fare Estimator




#	Distance (km)	Peak?	Student?		Expected result						What it checks
1	3		Yes	No			GH₵6.00							Short trip, peak fare
2	3		No	No			GH₵4.50							Short trip, off-peak fare
3	3		Yes	Yes			GH₵4.80							Student discount on 6.00
4	3		No	Yes			GH₵3.60							Student discount on 4.50
5	5		Yes	No			GH₵6.00	Boundary: exactly 5 km counts as short
21	0		Any	Any			Invalid input: Distance must be greater than 0 km.	Zero is rejected
22	-3		Any	Any			Invalid input: Distance must be greater than 0 km.	Negative is rejected
23	(empty)		Any	Any			"Enter a distance to see your fare"			Blank field




https://claude.ai/artifact/9G77G2LN5CqEpr5TV1mYC2


I can still see my main fare formulas, peak hour and student discount check, and negative distance validation, but my terminal input() prompts turned into buttons and text boxes.

Yes, the app's highest peak price was lower for a 6 km peak trip because it discounted the 6 km peak trip by the 20% before adding the highest peak price. This was picked up by repeating the test numbers with both programs.

There were also some fancy characters added by the AI and extra options for route-mapping which I didn't need. This seemed unnecessary and cluttered.

It can actually be used by daily Accra commuters and students, if I replace my guesstimated per-km costs with actual GPRTU stop to stop fares to begin with.