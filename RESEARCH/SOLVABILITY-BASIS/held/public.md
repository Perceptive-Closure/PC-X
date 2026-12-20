# Held-out family v1

**Field.** Elementary convex analysis on the real line.

**Native scope.** A finite nonempty list of closed intervals I_i = [a_i,b_i] lies in D = [L,U]. Endpoints are integers, L < U, singleton intervals and repetitions are allowed. One real x in D serves the whole list. Its total deviation is the sum over occurrences of dist(x,I_i), where dist(x,I) = min{|x-y| for y in I}. A nonnegative rational budget B permits total deviation at most B. Local choices may vary by occurrence.

**Permitted interface.** The input gives only the unsorted list, D and B in binary, with B represented by numerator and positive denominator. Use exact arithmetic, order comparisons and explicit finite operations. Account for preprocessing and witness encoding. No solution, cost table, optimizer or certificate is supplied.

**Prediction question.** For all such lists and budgets, when can one shared choice meet the budget? Predict a sharp lower bound in the interval data and an attaining construction. How can a reader check failure, and when are the separate local minima simultaneously attainable?
