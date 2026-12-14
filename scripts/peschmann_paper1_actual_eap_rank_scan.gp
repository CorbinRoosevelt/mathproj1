/* Compare the actual Jacobian of Paper 1's quartic E_A' quotient
   against the companion-code Weierstrass model for all coprime
   1 <= a < b <= 19 specializations. */
total = 0;
actual_rank0 = 0;
actual_positive = 0;
actual_uncertain = 0;
code_rank0 = 0;
mismatch = 0;

scanpair = (a,b) ->
{
  local(s0,vval,ra,rc);
  s0 = a/b;
  vval = 8*s0*(1-s0^2)/(1+s0^2)^2;
  ra = ellrank(ellinit([0,8,0,16-4*vval^2,0]));
  rc = ellrank(ellinit([0,2/vval,0,-1,-2/vval]));
  total = total + 1;
  actual_rank0 = actual_rank0 + (ra[2] == 0);
  actual_positive = actual_positive + (ra[1] > 0);
  actual_uncertain = actual_uncertain + (ra[1] < ra[2]);
  code_rank0 = code_rank0 + (rc[2] == 0);
  mismatch = mismatch + (rc[2] == 0 && ra[1] > 0);
  if(rc[2] == 0 && ra[1] > 0,
    print("MISMATCH s=",a,"/",b," actual=",ra," code=",rc), 0);
  if(s0 == 1/4,
    print("CHECK s=1/4 actual=",ra," code=",rc), 0);
  0
};

for(a=1,19,
  for(b=a+1,19,
    if(gcd(a,b) == 1, scanpair(a,b), 0)
  )
);

print("SUMMARY total=",total,
      " actual_rank0=",actual_rank0,
      " actual_positive=",actual_positive,
      " actual_uncertain=",actual_uncertain,
      " code_rank0=",code_rank0,
      " code_rank0_but_actual_positive=",mismatch);
quit;
