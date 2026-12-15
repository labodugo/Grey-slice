## ToDo


-add link to the repo on the exports 

-Calculate cost of the camera (grey cardboard+ paper, plates,)   

- Allow front standard size to be independent from the back in size (for now it is equal to rear standard height).

- Make large variables to make creating new parts faster and easier? (like `"fW_m_2w_T"` for `film_width + margin + 2*wall - tolerances`) or better nomenclature:
   `X_film`       
   `{film length}`

   `X_first_wall`       
   `{film length + margin}`

   `X_second_wall-tolerance`
   `{film length + margin + wall_thickness - tolerance}`

   `X_third_wall`
   `{film length + margin + wall_thickness + wall_thickness}`
 
  (first, second, third wall from the inside)


- for pdf export, combine all part of the same layer on one sheet.

- for pdf export, combine all exported pdf in one to print everything at once. 


- Integrate a bellows pattern generator directly into the Python script (for now, paid online generator) or find another way

- (for me) Include my DIY lens plans 
using standard achromatic lenses (in a general section about lenses) and make a housing design practical to hand cut (not too many round pieces)

- (for me) Design and integrate a guillotine shutter with parametric variables for different shutter speeds. (who is part of the lens or external..)
 

- Rewrite to be pure Python that writes SVG files directly. 

- Host a web-based version of the generator (or just recommend a web Python interface to just paste the program inside?)

- Make a film back that uses 120 film (only using 2 parts, sandwiched using back locking bars?)

- Message the guy from the online bellows calculator to see if I can put the pattern for the 6/17.8 freely on the repo (and pre-cut it into multiple A4 sheets easy to align with alignment lines)

- Make a PDF that names every measurement and make the program create a `.txt` with every measurement 

- Different side finish? Like a wave pattern? 


---
