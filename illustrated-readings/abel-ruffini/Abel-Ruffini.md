# Abel–Ruffini

*Why the general quintic has no solution by radicals*

Prerequisites include basic group theory, finite extensions, the embedding extension theorem and the degree formula for finite Galois extensions. Products of permutations act from right to left.

## The question

**1. Why does a formula for the roots put a restriction on the *permutations* of the roots?**

**2. A formula tells us what to compute.**  
A permutation tells us what can change while every algebraic relation over the coefficient field remains true.

**3. The bridge is a single radical.**  
If two quantities have the same nonzero fifth power, their ratio is a fifth root of unity.

**4. So a fifth root can move only by a *multiplier*.**  
What happens when we compose two such moves?

**5. If both moves fix the multipliers, composition just multiplies them.**  
And multiplication commutes.

**6. That observation will carry most of the proof.**  
We have to arrange things so that it applies at every level, even after we bring in all the conjugates.

## The polynomial and its group

**7. Let F be a field of characteristic zero.**  
Keep ℚ in mind. For the general quintic we’ll use a field of rational functions.

**8. Let f be a separable polynomial over F.**  
Write K for its splitting field, the field generated over F by all its roots.

**9. G = Gal(K/F)**  
An element of G is an automorphism of K fixing every element of F.

**10. Where can an automorphism send a root?**  
Applying it to the equation f(r) = 0 leaves the coefficients fixed. So the image of r is another root.

**11. Knowing the images of all the roots determines the automorphism.**  
Those roots, together with F, generate K. Thus the permutation action is faithful.

**12. For a quintic we have G ≤ S₅.**  
Equality requires proof. A permutation may violate a relation among the roots.

**13. Our first goal is an implication.**  
If the roots can be expressed by radicals over F, then G is solvable.

**14. Our second goal is to find the group of the *general* quintic.**  
We’ll prove that every permutation is possible there, and that S₅ is not solvable.

## Reading a field tower from the top

**15. Pause over three fields.**  
F ⊆ M ⊆ L. Assume L/F and M/F are finite Galois extensions.

**16. Keep L fixed at the top.**  
As the field we insist on fixing grows, the group of allowable automorphisms shrinks.

**17. G₀ = Gal(L/F) and H = Gal(L/M)**  
Both groups act on L. Members of H have the additional obligation to fix M pointwise.

**18. J = Gal(M/F)**  
This group acts on M itself. How does it arise from the two groups acting on L?

**19. Restrict each automorphism to M.**  
Define ρ from G₀ to J by ρ(σ) = σ restricted to M.

**20. Why does the image stay in M?**  
Normality of M/F ensures that every F-conjugate of every element of M lies in M.

**21. Why is ρ onto?**  
By the field embedding extension theorem, an F-automorphism of M extends to an embedding of L into an algebraic closure.

**22. Normality of L/F brings the image back to L.**  
The extended embedding is therefore an automorphism of L. Every member of J has a lift.

**23. Which moves become invisible on M?**  
Exactly those fixing M pointwise. Thus ker ρ = H, and H is normal in G₀.

**24. G₀/H ≅ J**  
Two moves on L give the same move on M precisely when they belong to the same coset of H.

## Six moves seen as two

**25. Take the splitting field of T³ − 2 over ℚ.**  
Let a be the real cube root of 2 and ω a primitive cube root of unity.

**26. L = ℚ(a, ω) and M = ℚ(ω)**  
The three roots are a, ωa and ω²a.

**27. The degree of L over ℚ is six.**  
Eisenstein at 2 gives degree three for a. Adjoining the nonreal ω to the real field ℚ(a) doubles it.

**28. Six distinct permutations of three roots exhaust S₃.**  
Here G₀ ≅ S₃. The quadratic field M has J ≅ C₂.

**29. Fix ω and choose the image of a.**  
There are three choices, since [L : M] = 3 and L/M is Galois. They rotate the three roots.

**30. H ≅ C₃**  
Each rotation looks like the identity when we restrict it to M.

**31. Complex conjugation swaps ω and ω².**  
It fixes a and interchanges the other two roots. Compose it with any rotation and its action on M stays the same.

**32. S₃/C₃ ≅ C₂**  
The six moves fall into two sets of three. On M we see only which set a move belongs to.

**33. Could we instead take M = ℚ(a)?**  
A rotation sends a outside the real field. Restriction then fails to give an automorphism of M.

**34. This is why normality matters.**  
We’ll need restriction repeatedly, and fields obtained by taking radicals need not be normal.

## The hypothetical formula

**35. Suppose all the roots of f are expressible by radicals.**  
List the radicals in the order in which they are needed. Combine the lists if different roots use different formulas.

**36. Call the successive fields R₀, R₁, …, Rₘ.**  
Start with R₀ = F. At each step adjoin one radical. Field arithmetic takes place within the current field.

**37. At step i write Rᵢ = Rᵢ₋₁(αᵢ).**  
For some positive integer nᵢ the power αᵢ raised to nᵢ belongs to Rᵢ₋₁. Skip trivial steps, including a root of zero.

**38. K ⊆ Rₘ**  
The field containing everything used in the calculation contains every root, hence the splitting field.

**39. Why keep two letters?**  
K contains exactly what the roots generate. The formula may use auxiliary quantities outside K.

**40. There are two obstacles.**  
An automorphism might move the roots of unity. And a radical field might omit some conjugates.

## Fixing the multipliers

**41. Let N be the least common multiple of all the radical exponents.**  
Use N = 1 if no radicals are needed. Choose a primitive Nth root of unity ζ.

**42. Set L₀ = F(ζ).**  
Every root of unity required at any later step is a power of ζ.

**43. Why can we afford this extra step?**  
L₀ is the splitting field of Tᴺ − 1 over F. Its Galois group is abelian.

**44. Every automorphism sends ζ to a primitive power of ζ.**  
If the exponents for two moves are a and b, their composite has exponent ab modulo N.

**45. Since ab = ba, the composites agree on ζ.**  
They also agree on F. That determines them everywhere on L₀.

**46. Now consider one radical over a field B containing all nth roots of unity.**  
Suppose αⁿ = c, where c is nonzero and belongs to B.

**47. Every conjugate of α over B is of the form uα.**  
Here uⁿ = 1. In fact all roots of Tⁿ − c already belong to B(α).

**48. For σ fixing B, write σ(α) = uα.**  
For τ fixing B, write τ(α) = vα.

**49. Then στ(α) = σ(vα) = vuα.**  
The crucial equality is σ(v) = v. That is what adjoining the roots of unity bought us.

**50. Similarly τσ(α) = uvα.**  
The composites agree on α and on B. So Gal(B(α)/B) is abelian.

**51. Why didn’t this make S₃ abelian?**  
In our cubic example conjugation sends ω to ω². It is excluded only after we insist on fixing ℚ(ω).

## Bringing in the conjugates

**52. A step can be Galois over the preceding field and still fail to be normal over F.**  
We want every level to be normal over F. We must check the cost of doing that.

**53. For example, take the positive fourth root of 2 over ℚ.**  
Two square-root steps suffice. Even so, the resulting real field omits the imaginary fourth roots.

**54. Work in one algebraic closure of F.**  
Let Lᵢ be the normal closure over F of the field generated by L₀ and Rᵢ.

**55. Thus Lᵢ contains every F-conjugate of every radical used through step i.**  
The closures are nested. Each Lᵢ/F is finite Galois since we are in characteristic zero.

**56. What must we add to Lᵢ₋₁ to obtain Lᵢ?**  
Just the F-conjugates of αᵢ. All conjugates from the earlier steps are already present.

**57. Why is that list sufficient?**  
Adjoin all those conjugates. Any F-embedding preserves the preceding normal field and permutes the list, so the new field is normal over F.

**58. Why is the list necessary?**  
Every normal extension of F containing αᵢ must contain all its conjugates. So we have exactly Lᵢ.

**59. Fix a step. Write B = Lᵢ₋₁ and n = nᵢ.**  
Write α = αᵢ and c = αⁿ. Recall that c belongs to Rᵢ₋₁, hence to B.

**60. Take any F-conjugate β of α.**  
Choose an F-automorphism γ of the algebraic closure with γ(α) = β.

**61. Then βⁿ = γ(c) ∈ B.**  
Here γ need not fix c. What matters is that γ carries B onto B, by normality over F.

**62. That is the key to the whole construction.**  
The different conjugates may have different nth powers. Every one of those powers is already downstairs.

**63. Let σ and τ belong to Gal(Lᵢ/B).**  
For each generator β, write σ(β) = uβ and τ(β) = vβ. The multipliers may depend on β.

**64. Both multipliers belong to B.**  
As before, στ(β) = vuβ and τσ(β) = uvβ. This works separately for every generator.

**65. The two composites agree on a generating set.**  
They commute on all of Lᵢ. The enlarged step is still abelian.

## Turning the tower upside down

**66. Let L = Lₘ, the largest field in our new tower.**  
We have F ⊆ L₀ ⊆ ⋯ ⊆ L, and K ⊆ L. We need no particular position for K among the intermediate levels.

**67. Write Γ = Gal(L/F).**  
For each i set Hᵢ = Gal(L/Lᵢ). So Hᵢ consists of the moves upstairs that are invisible on Lᵢ.

**68. The fields go up. The groups go down.**  
Γ ⊇ H₀ ⊇ H₁ ⊇ ⋯ ⊇ Hₘ = {1}.

**69. First restrict Γ to L₀.**  
The kernel is H₀. Hence Γ/H₀ ≅ Gal(L₀/F), the abelian group from the roots of unity.

**70. Now fix a step and restrict Hᵢ₋₁ to Lᵢ.**  
Members of Hᵢ₋₁ act on L and fix Lᵢ₋₁. Their restrictions act on Lᵢ and still fix Lᵢ₋₁.

**71. This is our three-field argument again.**  
Use Lᵢ₋₁ as the base, Lᵢ as the middle and L as the top. Restriction is onto and the kernel is Hᵢ.

**72. Hᵢ₋₁/Hᵢ ≅ Gal(Lᵢ/Lᵢ₋₁)**  
The group on the right is abelian by the calculation with the conjugates.

**73. Each group in the descending chain is normal in the preceding group, with abelian quotient.**  
The chain ends at the identity. This is the definition of a *solvable group*.

**74. We have proved that Γ is solvable.**  
The group we set out to study was G = Gal(K/F). How do we get back to it?

## Returning to the roots

**75. Restrict Γ to K.**  
Since K/F is Galois, this gives a surjective homomorphism π from Γ onto G.

**76. The kernel is Gal(L/K).**  
These moves can change auxiliary quantities while leaving every root of f untouched.

**77. G ≅ Γ/Gal(L/K)**  
Why must this quotient inherit solvability?

**78. Apply π to the entire descending chain.**  
Its first term becomes G. Its last term is still the identity.

**79. Take adjacent groups A and B in the chain, with B normal in A.**  
Conjugating π(B) by π(a) for a in A keeps it in π(B), since conjugation already did so upstairs.

**80. Why is π(A)/π(B) abelian?**  
For any a and b in A, the cosets aB and bB commute. So ab and ba differ by a member of B.

**81. Their images therefore differ by a member of π(B).**  
Every pair of cosets downstairs commutes too.

**82. We have reached the implication we wanted.**  
A polynomial solvable by radicals has a solvable Galois group.

**83. Read it backward by *contraposition*.**  
If the Galois group is not solvable, no radical formula can give all the roots.

## What blocks solvability?

**84. For a group P write P′ for its commutator subgroup.**  
It is generated by the elements aba⁻¹b⁻¹ as a and b range over P.

**85. Which elements must vanish to make a quotient abelian?**  
Every commutator must map to the identity. Killing all of them is also sufficient.

**86. If Q is normal in P, then P/Q is abelian exactly when P′ ⊆ Q.**  
Also P′ is normal, since conjugating a commutator gives another commutator.

**87. So the fastest possible descent starts with P′.**  
Repeat the operation on P′ itself. This produces the derived series.

**88. Why can no other chain outrun it?**  
Every commutator in a subgroup is also a commutator in the larger group. If A ⊆ B then A′ ⊆ B′.

**89. After one step every chain with abelian quotients still contains P′.**  
Inductively, after two it still contains P″, and likewise at each subsequent step.

**90. Thus P is solvable exactly when its derived series reaches {1}.**  
If it reaches a nontrivial group equal to its own commutator subgroup, it stays there forever.

**91. For S₃ the descent is short.**  
The sign map gives S₃′ ⊆ A₃. Since S₃ is nonabelian, S₃′ is nontrivial. The order of A₃ is prime, so S₃′ = A₃.

**92. Then A₃′ = {1}, since A₃ is cyclic.**  
What changes when we move from three letters to five?

## The first step from S₅

**93. The sign map still gives an abelian quotient of order two.**  
Its kernel is A₅, the even permutations. Thus S₅′ ⊆ A₅.

**94. For the reverse inclusion, take two transpositions sharing a letter.**  
With a = (12) and b = (23), the commutator is abab = (123)² = (132). Compose right to left.

**95. Relabeling gives every 3-cycle.**  
It remains to see that the 3-cycles generate all even permutations.

**96. An even permutation is a product of an even number of transpositions.**  
Group them into pairs. Equal transpositions cancel. A pair sharing one letter gives a 3-cycle.

**97. What about a disjoint pair?**  
For example, (12)(34) = (132)(134). Relabeling handles any disjoint pair.

**98. Therefore S₅′ = A₅.**  
The same argument gives Sₙ′ = Aₙ for every n ≥ 3.

**99. Now we need A₅′.**  
It is normal in A₅. If A₅ is simple and nonabelian, what choices are left?

## Why A₅ is simple

**100. A simple group has no normal subgroups other than itself and the identity subgroup.**  
We’ll see why the arithmetic of A₅ leaves no room for another one.

**101. The order of A₅ is 5!/2 = 60.**  
Every normal subgroup is a union of conjugacy classes containing the identity. Its order must also divide 60.

**102. First count the even permutations by cycle type.**  
Besides the identity, the possibilities are 3-cycles, pairs of disjoint transpositions and 5-cycles.

**103. There are 20 three-cycles.**  
Choose three of five letters in ten ways, then choose one of the two orientations.

**104. There are 15 double transpositions.**  
Choose the fixed letter in five ways. The other four can be paired in three ways.

**105. There are 24 five-cycles.**  
Fix the first letter in the written cycle and arrange the other four in any order.

**106. 1 + 20 + 15 + 24 = 60**  
These are counts by type. Conjugation inside A₅ allows only even relabelings, so a type might split.

**107. How large is the class of an element g?**  
Under conjugation the stabilizer is its centralizer, the elements commuting with g. Orbit–stabilizer gives 60 divided by the centralizer’s order in A₅.

**108. Consider (123).**  
A commuting permutation preserves its three-letter orbit. There it is a power of (123), determined by the image of 1.

**109. On the remaining letters it can only fix both or interchange them.**  
Interchanging them is odd. So the centralizer in A₅ has order three, giving a class of 20.

**110. Next consider (12)(34).**  
A commuting permutation fixes 5, can interchange the two pairs and can flip each pair independently.

**111. That gives eight choices in S₅.**  
Exactly half are even, since multiplying by the commuting odd permutation (12) pairs even choices with odd ones.

**112. The centralizer in A₅ has order four.**  
The class therefore contains all 15 double transpositions.

**113. Finally consider (12345).**  
Once a commuting permutation sends 1 somewhere, commuting with the cycle forces the images of all remaining letters.

**114. Only the five powers of the cycle commute with it.**  
All five are even. The class has size 60/5 = 12.

**115. The same calculation works for every 5-cycle.**  
So the 24 five-cycles form *two* classes of 12.

**116. The class sizes are 1, 20, 15, 12, 12.**  
Start with 1 and add any selection of the other four sizes.

**117. Which totals lie strictly between 1 and 60?**  
13, 16, 21, 25, 28, 33, 36, 40, 45 and 48.

**118. None divides 60.**  
Lagrange’s theorem rules out every one. Thus A₅ is simple.

**119. It is also nonabelian.**  
For example, (123) and (345) send 3 to different places when composed in opposite orders.

**120. So A₅′ cannot be trivial.**  
Since A₅′ is normal in A₅, simplicity forces A₅′ = A₅.

**121. S₅ ⊋ A₅ = A₅′ = ⋯**  
The descent stops making progress. S₅ is not solvable.

## Why the general quintic has group S₅

**122. One question remains.**  
Why should the general quintic allow all 120 permutations of its roots?

**123. Build it from the roots outward.**  
Take x₁, x₂, x₃, x₄, x₅ algebraically independent over ℚ. Let K be the rational function field they generate.

**124. Algebraic independence means no nonzero polynomial over ℚ vanishes on this tuple.**  
Consequently every permutation of the five variables defines an automorphism of K. The inverse permutation undoes it.

**125. Let eⱼ be the sum of all products of j distinct variables.**  
Thus e₁ is their sum, e₂ the sum of their ten pairwise products, and e₅ their product.

**126. Put F = ℚ(e₁, e₂, e₃, e₄, e₅).**  
Every permutation fixes every eⱼ and therefore fixes F pointwise.

**127. Form the monic polynomial with these five roots.**  
Multiplying the factors T − xᵢ gives T⁵ − e₁T⁴ + e₂T³ − e₃T² + e₄T − e₅.

**128. The splitting field over F is exactly K.**  
Every permutation gives an F-automorphism. Conversely every F-automorphism permutes the roots and is determined by that permutation.

**129. Gal(K/F) ≅ S₅**  
We have the right group. Have we quietly imposed some relation on the coefficients?

**130. We need five independent coefficients.**  
Otherwise we might have proved a theorem about a special family.

**131. Here is a direct check using leading terms.**  
Order monomials lexicographically, comparing the exponent of x₁ first, then x₂, and so on. The larger first difference wins.

**132. The leading monomial of eⱼ is the product of the first j variables.**  
For example, e₂ starts with x₁x₂ and e₃ starts with x₁x₂x₃.

**133. Take a product of powers of the five e’s.**  
Call the five exponents a, b, c, d, e in order. Leading monomials multiply in lexicographic order.

**134. The exponents in the leading monomial are**  
a + b + c + d + e, then b + c + d + e, then c + d + e, then d + e, then e.

**135. Can two different products have the same leading monomial?**  
No. Successive differences recover a, b, c and d. The last exponent gives e.

**136. In any nonzero polynomial in the e’s, take the largest of those leading monomials.**  
No smaller term can cancel it. So the polynomial cannot vanish.

**137. The five elementary symmetric functions are algebraically independent.**  
Changing alternating signs preserves independence. Our polynomial really is the general monic quintic.

## Abel–Ruffini

**138. A radical formula for the general quintic would place its roots in a radical tower over F.**  
That would force Gal(K/F) to be solvable.

**139. But Gal(K/F) is S₅.**  
Its derived series reaches A₅ and stays there.

**140. So the general quintic has *no solution by radicals*.**  
Dividing by the leading coefficient reduces a quintic to monic form.

**141. What if we asked for only one root?**  
In the general quintic all five roots are conjugate. Each permutation of K extends to the algebraic closure over F.

**142. Apply those extensions to a radical expression for one root.**  
They preserve the field operations and power equations. We would get radical expressions for all five roots, which we have ruled out.

**143. Individual quintics can still be solvable by radicals.**  
For T⁵ − 2, one fifth root of 2 and the fifth roots of unity give all five roots.

**144. What made the general case different?**  
Taking radicals forces the symmetries to break down in abelian stages. The even permutations of five independent roots resist every further such reduction.
