# Grey-slice  
# REPO NOTE FINISHED, NOT READY YET 
A mostly accessible, parametric, DIY medium/large format field camera who can be built with basic tools, stacked grey cardboard, and paper.
And can easily be modified/adapted and built with different material (like laser cut acrylic panels)


---


<img width="250" src="images\1796484515625.jpg" />
<img width="250" src="images\1796484515602.jpg" />
<img width="260" src="images\Capture d'écran 2026-12-05 203331.jpg" />

##  Features & Design

### Build Principle
To keep things accessible, the camera body is  built entirely from stacked layers of grey cardboard glued together with wood glue(but other material could be used). The core design is parametric, meaning it can be scaled to any size like sub-miniature to ulf.
And because the desing is simple it can be easely modified/adapted.

### Size consideration
In this repo, you will find already exported file, I chose the size 6/17.8cm because it's a quarter of a 24/17.8 cm photo paper


### Paper Bellows
Using a DIY bellows provides full lens movements and the ability to change focal lengths. While made of paper, it is inexpensive, easy to fold, and simple to patch/reinforce with black tape.


### Modular Focusing System
The front and rear standards are independent and modular. They rely on simple tripode hole to attache on existing gear you might already have:
*   Basic setup: Two tripods (or one tripod and a flash plate) holding the front and rear standards separately.
*   My setup : One tripod holding the rear standard with macro focusing rail bewin, with a magic arm attached to the front standard. This allows for precise focusing and movement.

<img width="220" src="images\1796459295978.jpg" />
<img width="250" src="images\1796484515426.jpg" />
<img width="300" src="images\IMG_20260724_172522coi.jpg" />

### Film Back
The film back features a simple dark slide locking mechanism consisting of two bars loxking on the side of the dark slide, to improve light tightnesse, the dark-slide is never fully remove from the back, it is lock on the top edge edge. By default the slit is on top (to avoid putting mass on the side) but you can invert x and y mesurment to put it on the side.
As for the film monting, it is ment to be held by weak double sided tape (who is quite nice for paper) but feel free to do you own holding machanisme(like reels on the side or other method)

And modding the back is verry easy, like doing an deep back to use objects coated in photo emulsion as film, 

<img width="300" src="images\1796484515503.jpg" />
<img width="300" src="images\1796484515478.jpg" />

### Interchangeable Lens Boards
The lens board is extremely simple: a square of grey cardboard with a hole cut in the center. 

### Shutter
Currently, exposures are made using a simple lens cap (relying in verry low iso or/and nd filter/small aperture) but a guillotine-style shutter is in development.

### material
The camera can be built with multiple kind of material, but the easier and most accessible are : grey cardboard for the body and paper for the bellow, both who can be found at art store

but other material could be used if you have the tools or will order cutter part online, like opaque plastic plate laser cutted, hard wood sheet, leather/fabric for the bellow...

---

##  Materials & Tools

### Raw Materials
- grey cardboard sheets (3mm preference)
- Black Canson paper (160-200g)
- 2x plates with standard tripod hole
- Tracing paper or plexiglass + fine grinding powder
- Wood glue

### Tools & Consumables
- Metal ruler (Mandatory for cutting with utility knife)
- T-square or set square
- utility knif
- precision craft knife
- Précise pénil
- somes flat heavy objects (books) or clamps
- paintbrush for glue


<img width="500" src="images\1796484515529.jpg" />


---

##  Getting the plan

The files for the 6/17.8cm vertion are direcly on the repo on différent format:
-dxf and svg for laser cut
-annotated pdf at scale for hand cutting



But if you want any other size, the camera's parts  generated using a parametric Python script based on SolidPython (an OpenSCAD translator). By inputting your desired dimensions, the program exports every part into ordered folders.

**Prerequisites:**
1. Install [Python](https://www.python.org/)
2. Install [SolidPython](https://github.com/SolidCode/SolidPython)
3. Install [OpenSCAD](https://openscad.org/)  (2025.08.17 or later for pdf export, last stable vertion is from 2021)
4. Install [VScode](https://code.visualstudio.com/)
5. Install python and openscad addon on vscode

(it should be possible to run the programme with fewer instals)

**Running the program:**
1. Open the programme folder inside vscode and then the programme file, modify the variables for your desired camera size and other parameter :
   -file_format: Can be `".dxf"`, `".svg"` or `".pdf"`
   -previs = `False` will outpout the files in ordered folder, `True` will generate a .scad to prevew in openSCAD
   -openscad_path = put the path to the openscad .exe like `"D:\Programmes\openscad\openscad.exe"`
   -film_height = height of the film in mm you can intervert height and lenght to put the film holder slit on the side
   -film_length = //
   -wall_thickness = wall thikness is the thiknesse of the wall, "light joint" and locking bars
   -sheet_thickness = is the thikness of your grey cardboard 
   -lens_plate_hole_diameter = is the diamiter of the hole to fit your lens 
   -bypass_hole_too_big = if the hole is too big and would colide with other part(like lens plate locking rode) it will show an error message directely on the lens plate, but if you know what your doing you can change the parameter from False to True 
   -margin_film = is the margine betwine the side of the film and the wall 
   -tolerance_between_parts = is the tolerences bewine front standard-lens plate and back standard and film holder 
   -tolerance_fine = is the tolerences of the locking mechanisme
 

when in presvis= true, pour choisir quelle pièce afficher ou cacher, il faut mettre un # au début des lignes que vous voulez cacher, et faire attention à bien aller à la bonne section du code, mettre des hashtag sur cette partie cachera uniquement la pièce en mode presvisulaisation, quand le presvise est true, toutes les pièces sont exporter



<img width="400" src="images\Capture d'écran 2026-12-05 204823.jpg" />


3. Run the script.
4. The program will output in the program location organized folders containing SVG/DXF/pdf files for each slice.

**file nomenclature:**
Files are named using the following logic: `PartName_SliceHeight_PieceIndex.svg`
*(Example: `Front_Standard_3_c.svg`)*
*   `Front Standard`: The name of the assembly.
*   `3`: The layer number, counting from the back of the camera to the front (this is the 3rd layer).
*   `c`: The 3rd piece of this specific layer.

*(Note: I will at some point include a web app to generate these files online without any installation, or a standalone python script who can run in online python executor)*

---

## Build Instructions

### 1. Tracing the Panels
If cutting by hand,you can upload the DXF files to a free viewer like [Materlogic](https://materlogic.com/en/dxf-viewer) to get the exact dimensions. Use a pencil and a set-square to trace each piece onto your cardboard, ensuring the corners are perfectly square and parallel.
you can also print all pieces .pdf on paper and glue (with a light glue spray) the paper on grey cardboard to see where to cut directly 

### 2. Cutting the Cardboard
**Safety first:** Always use a metal ruler. A plastic ruler will catch the blade and cut your fingers. 
*   Do not try to cut through the 3mm cardboard in one pass. Make multiple light passes.
*   You cane use a utility-knife straight lines (don't forget to snap off or replace blades frequently to get cleaner result).
*   And an X-Acto knife for detailed edges and precise corners.

you can also , if you have one, laser cut everyching, or inse an online laser cutting services.

<img width="250" src="images\1796500801334.jpg" />


### 3. Gluing the Assembly
Wood glue (PVA) is cheap and works perfectly for grey cardboard. 
1. Paint the glue onto the surface using a brush for an even coat.
2. Align the layers carefully.
3. Place a heavy book on top or use clamps to hold it flat. **Do not apply too much pressure**, as this can warp the cardboard and make harder the fit of the parts. 
*(Optional: You can dye the wood glue black before applying to ensure perfect light-tightness, though this is is overkill).*

<img width="350" src="images\1796500801231.jpg" />

### 4. Making the Bellows
The bellows are made from thick black Canson paper.(160-200g)

1. Generate your bellows pattern. (I used the calculator at [apenasimagens.com](https://apenasimagens.com/en/bellows-project-tailor-made-for-you/) — it costs 25,00 BRL (≈4€50) but provides a custom pattern).
2. Slice the pattern into multiple A4 sheet, print them, and tape them together.
3. Tape the pattern over your black paper and trace the folding lines using a ballpoint pen. **Press lightly** just enough to score the paper without tearing it.(If the pattern is larger than your paper, glue multiple sheets together).
4. Cut out the exterior shape. 
5. Glue the ends of the sheet to form a tube, and begin carefully folding the ridges along your scored lines.

<img width="250" src="images\IMG_20260626_151021.jpg" />
<img width="320" src="images\IMG_20260626_154653.jpg" />
<img width="320" src="images\IMG_20260626_161644.jpg" />
<img width="320" src="images\1796500801432.jpg" />
<img width="320" src="images\IMG_20260626_173047.jpg" />



## Using Grey-slice

### Durability & Storage
Because the camera is made of paper and cardboard, it is not weather-sealed and must be stored in a relatively dry environment. However, its material makes it easy to repair, patch, or reglue if damaged.

### Transport 
The bellow make the camera relatively compact when folded and with mini tripod, the 6/18cm version can fit in a small camera bag,
even the ULF vertion, like 20/50cm,can fit in a big bag, with the tripod on the side, and other accessories in a small bag.

<img width="320" src="images\1796484515455.jpg" />
<img width="320" src="images\1796484515402.jpg" />

<img width="320" src="first prototype (20-50cm)\1796484515356.jpg" />
<img width="300" src="first prototype (20-50cm)\1796484515378.jpg" />
 


### Film Recommendations
Because the camera currently relies on a lens cap instead of a mechanical shutter (for now), exposure times need to be long. So a verry low iso is helpful.

I mostly use photo paper developed in reversal chemistry, (permanganates potatium + sulfuric acide bleach) this give a verry nice way to present and encadre the pictur who where directely in the camera.

As for the use of 120 film, I haven't planned yet to build a film holder who can advance the film, so you need to cut it in section and shoot them one by one.

---

To Do

-clean the read me 
    add pictures, shooter du 6/18
    
-juste rename the "export" folder to be like 
"export_svg_60_170"

-rassemble part from the same layer when pdf export



---
make public + Reddit 
---


-add a option to create .txt with bellow parameters to input on the online calculator


-Allow front standard size to be independent from the back in size (for now it is equal to rear standard height).

-Integrate a bellows pattern generator directly into the Python script. (for now, paid online generator) or find an other way

- (for me)include m'y diy lens plans 
using standard achromatic lenses (in a general section about lenses) and do a housing disinge practical to hand cut (not too mutch round peces)

-(for me)Design and integrate a guillotine shutter with parametric variables for different shutter speed.

-reright to be only python who right Svg file directly. 

-Host a web-based version of the generator(or juste recommand a web python interface to juste paste the programme inside?

-add variable for laser with compensation ?

-do grand variable to make creating new part faster and easier to make? (like "fW_m_2w_T" pour filmwith+margine+2wall-tolerences) or better nomenclature:
X_film       
{film legnth}

X_first_wall       
{film legnth + margine}

X_second_wall-tolerence
{film legnth + margine + wall thickness - tolerence}

X_third_wall
{film legnth + margine + wall thickness + wall thickness}
 
(first second third wall from the inside)


-do a film back who use 120 film (only using 2 part (sandwiches using back locking barr?) and advance the film by pushing directly the backing paper?


-message the guy form the online bellow calculator to see if if I can put the pattern for the 6/17.8 freely on the repo (and pre cut it in multiple A4 easy to align with alignment lines)

-make a pdf who name every measurement and make the programme create a txt with every measurement 

- different side finish ? like whave patern? 


---
