Status
0    112031
1     36639

* Almost 75% are non defaulters and 25% are defaulters

1. Cleaned up numerical values using  median.
2. Cleaned up categorical values using mode.

* LTV or Loan To Value ratio is the value of property that's been mortgaged for the loan. Higher LTV means higher risk for the bank. Normally LTVs are around 0-100 and 150 in edge cases, but our dataset had mean LTV of 7000+. SO we filtered the column using a condition where only LTV 150 or lower remain. This made the mean LTV come down to approximately 72%
*
