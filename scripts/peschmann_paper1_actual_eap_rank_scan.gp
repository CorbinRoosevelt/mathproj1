/* Compare the actual Jacobian of Paper 1's quartic E_A' quotient
   against the companion-code Weierstrass model for every coprime
   1 <= a < b <= 19 specialization. */
{
  total = 0;
  actual_rank0 = 0;
  actual_positive = 0;
  actual_uncertain = 0;
  code_rank0 = 0;
  mismatch = 0;

  for(a = 1, 19,
    for(b = a+1, 19,
      if(gcd(a,b) == 1,
        {
          s = a/b;
          V = 8*s*(1-s^2)/(1+s^2)^2;

          /* From u^2=eta^4-4 eta^2+V^2, the birational map
             z=u+eta^2, x=2z-4, y=2 eta x gives
             y^2=x^3+8x^2+(16-4V^2)x. */
          Factual = ellinit([0,8,0,16-4*V^2,0]);
          Fcode = ellinit([0,2/V,0,-1,-2/V]);

          ra = ellrank(Factual);
          rc = ellrank(Fcode);
          total++;

          if(ra[2] == 0, actual_rank0++, 0);
          if(ra[1] > 0, actual_positive++, 0);
          if(ra[1] < ra[2], actual_uncertain++, 0);
          if(rc[2] == 0, code_rank0++, 0);

          if(rc[2] == 0 && ra[1] > 0,
            {
              mismatch++;
              print("MISMATCH s=",a,"/",b,
                    " actual=",ra," code=",rc);
            },
            0
          );

          if(s == 1/4,
            print("CHECK s=1/4 actual=",ra," code=",rc),
            0
          );
        },
        0
      )
    )
  );

  print("SUMMARY total=",total,
        " actual_rank0=",actual_rank0,
        " actual_positive=",actual_positive,
        " actual_uncertain=",actual_uncertain,
        " code_rank0=",code_rank0,
        " code_rank0_but_actual_positive=",mismatch);
}
quit;
