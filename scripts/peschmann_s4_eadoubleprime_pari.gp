default(realprecision, 80);
E = ellinit([1,-144,0,1548,396]);
print("E = ", E);
print("global root number = ", ellrootno(E));
print("ellrank effort 0 = ", ellrank(E));
print("ellrank effort 10 = ", ellrank(E,10));
print("analytic rank and leading derivative = ", ellanalyticrank(E));
