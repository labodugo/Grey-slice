# Grey-slice  

A mostly accessible, parametric, DIY medium/large format field camera that can be built with basic tools, stacked grey cardboard, and paper.
And it can easily be modified/adapted and built with different materials (like laser-cut acrylic panels).


---


<img width="250" src="images/1796484515625.jpg" />
<img width="250" src="images/1796484515602.jpg" />
<img width="260" src="images/Capture d'écran 2026-12-05 203331.jpg" />
<img width="300" src="images/1796484515529.jpg" />
<img width="300" src="images/posi paper scan .jpeg" />


(Images of the camera are not exactly the official design, the front standards are bigger to fit my already existing lens plates and the middle plate of the ballows are too big)



# Chapters 

[- General presentation](https://github.com/labodugo/Grey-slice#features--design)


[- To build it yourself](https://github.com/labodugo/Grey-slice#materials--tools)


- [Materials and tools](https://github.com/labodugo/Grey-slice#materials--tools)


- [Getting the blueprint](https://github.com/labodugo/Grey-slice#getting-the-plan)


- [Build instructions/recommendations](https://github.com/labodugo/Grey-slice#build-instructions)


[- Using it](https://github.com/labodugo/Grey-slice#using-grey-slice)

## Features & Design

### Build Principle
To keep things accessible, the camera body is built entirely from stacked layers of grey cardboard glued together with wood glue (but other materials could be used). The core design is parametric, meaning it can be scaled to any size, from sub-miniature to ULF.
And because the design is simple, it can be easily modified/adapted.

### Size Consideration
In this repo, you will find already exported files. I chose the size 6/17.8cm because it's a quarter of a 24/17.8 cm standard photo paper, making films easy to source and cheap. 

### Paper Bellows
Using a DIY paper bellows provides full lens movements and the ability to change focal lengths. While made of paper, it is inexpensive, easy to fold, and simple to patch/reinforce with black tape.


### Modular Focusing System
The front and rear standards are independent and modular. They rely on simple tripod holes to attach to existing gear you might already have:
*   Basic setup: Two tripods (or one tripod and a flash plate) holding the front and rear standards separately.
*   My setup: One tripod holding the rear standard with a macro focusing rail between, with a magic arm attached to the front standard. This allows for precise focusing and movement.

<img width="220" src="images/1796459295978.jpg" />
<img width="250" src="images/1796484515426.jpg" />
<img width="300" src="images/IMG_20260724_172522coi.jpg" />

### Film Back
The film back features a simple dark slide locking mechanism consisting of two bars locking on the side of the dark slide. To improve light-tightness, the dark slide is never fully removed from the back; it is locked on the top edge. By default, the slit is on top (to avoid putting mass on the side), but you can invert X and Y measurements to put it on the side.
As for the film mounting, it is meant to be held by weak double-sided tape (which is quite nice for paper), but feel free to make your own holding mechanism (like reels on the side or other methods).

And modding the back is very easy, like making a deep back to use objects coated in photo emulsion as film.

<img width="300" src="images/1796484515503.jpg" />
<img width="300" src="images/1796484515478.jpg" />

The locking mechanism of the dark slide can hold it closed or open. It works by having notches on the side of the dark slide and holes on the back to insert a locking bar into.

<img width="250" src="images/Capture d'écran 2026-12-06 215839.jpg" />



### Ground Glass
The ground glass can simply be made from tracing paper, though it is quite flimsy, or from a ground acrylic sheet. Glass could also be used, but it is too complicated/expensive for the project.


### Interchangeable Lens Boards
The lens board is extremely simple: a square of grey cardboard with a hole cut in the center. 

### Shutter
Currently, exposures are made using a simple lens cap (relying on very low ISO and/or ND filter/small aperture), but a guillotine-style shutter is in development.

### Material
The camera can be built with multiple kinds of materials, but the easiest and most accessible are: grey cardboard for the body and paper for the bellows, both of which can be found at an art store.

But other materials could be used if you have the tools or order laser-cut parts online, like laser-cut opaque plastic plates, hardwood sheets, leather/fabric for the bellows...

---

## Materials & Tools

### Raw Materials
- Grey cardboard sheets (3mm preferred)
- Black Canson paper (160-200g)
- 2x plates with standard tripod hole
- Tracing paper or plexiglass + fine grinding powder
- Wood glue

### Tools & Consumables
- Metal ruler (Mandatory for cutting with utility knife)
- T-square or set square
- A4 printer 
- Utility knife
- Precision craft knife
- Precise pencil
- Ballpoint pen
- Some flat heavy objects (books) or clamps
- Paintbrush for glue



---

## Getting the plan

*(Note: If you have trouble running the script, feel free to send me a message and I can upload the files for other sizes on GitHub if needed.)*

The files for the 6/17.8cm version are directly in the repo in different formats:
- DXF and SVG for laser cutting
- PDF at scale for hand cutting

 !WARNING! These plans will not work perfectly with a sheet thickness other than 3mm!

But if you want any other size, the camera's parts are generated using a parametric Python script based on SolidPython2 (an OpenSCAD translator). By inputting your desired dimensions, the program exports every part into ordered folders.

**Prerequisites:**
1. Install [Python](https://www.python.org/)
2. Install [SolidPython2](https://github.com/jeff-dh/SolidPython)
3. Install [OpenSCAD](https://openscad.org/) (2025.08.17 or later for PDF export; the last stable version is from 2021)


**Running the program:** (on Windows)
1. Modify the variables for your desired camera size and other parameters:
   - `file_format`: Can be `".dxf"`, `".svg"`, or `".pdf"`
   - `previs = False` will output the files in ordered folders; `True` will generate a `.scad` file to preview in OpenSCAD
   - `openscad_path` = put the path to the OpenSCAD `.exe` like `"D:\Programmes\openscad\openscad.exe"`
   - `film_height` = height of the film in mm (you can invert height and length to put the film holder slit on the side)
   - `film_length` = //
   - `wall_thickness` = thickness of the wall, "light seal", and locking bars and slide smocking mechanism, If the wall is smaller than 1cm I recommande to not include the slide lock mechanism. (by editing the file manually for now)
   - `sheet_thickness` = thickness of your grey cardboard 
   - `lens_plate_hole_diameter` = diameter of the hole to fit your lens 
   - `bypass_hole_too_big` = if the hole is too big and would collide with other parts (like the lens plate locking rod), it will show an error message directly on the lens plate, but if you know what you're doing you can change the parameter from `False` to `True` 
   - `margin_film` = margin between the side of the film and the wall 
   - `tolerance_between_parts` = tolerance between front standard / lens plate and rear standard / film holder 
   - `tolerance_fine` = tolerance of the locking mechanism
 

When `previs = True`, to choose which part to show or hide, put a `#` at the beginning of the lines you want to hide, and make sure to go to the right section of the code (at the end of the program). Putting hashtags on this part will only hide the part in preview mode.
When `previs = False`, all parts are exported.



<p align="center">
  <img width="400" src="images/Capture d'écran 2026-12-14 103345.jpg" />
</p>



2. Go to the program location, type cmd in the path, press enter.
<p align="center">
  <img width="400" src="images/Capture d'écran 2026-12-14 104807.jpg" />
</p>
3. Type "python Grey_Slice.py" and press enter
<p align="center">
  <img width="400" src="images/Capture d'écran 2026-12-14 104852.jpg" />
</p>
4. The program will output organized folders containing SVG/DXF/PDF files for each slice in the program location.

**File nomenclature:**
Files are named using the following logic: `PartName_SliceHeight_PieceIndex.svg`
*(Example: `Front_Standard_3_c.svg`)*
*   `Front Standard`: The name of the assembly.
*   `3`: The layer number, counting from the back of the camera to the front (this is the 3rd layer).
*   `c`: The 3rd piece of this specific layer.

*(Note: I will at some point include a web app to generate these files online without any installation, or a standalone Python script that can run in an online Python executor)*

---

## Build Instructions

### 1. Tracing the Panels
If cutting by hand, you can trace in two ways:

The easiest one is by printing every PDF file on paper (be careful to get the scaling right), then apply spray glue only on the paper, let it dry, and stick it on the grey cardboard. It works great, very reliable, but only if the camera fits on an A4 sheet.

<img width="250" src="images/IMG_20261206_154908.jpg" />
<img width="250" src="images/IMG_20261206_155832.jpg" />
<img width="250" src="images/IMG_20261206_161032.jpg" />

You can also upload the DXF files to a free viewer like [Materlogic](https://materlogic.com/en/dxf-viewer) to get the exact dimensions. Use a pencil and a set square to trace each piece onto your cardboard, ensuring the corners are perfectly square and parallel.


### 2. Cutting the Cardboard
**Safety first:** Always use a metal ruler. A plastic ruler will catch the blade and cut your fingers. 
-   Do not try to cut through the 3mm cardboard in one pass. Make multiple light passes.
-   You can use a utility knife for straight lines (don't forget to snap off or replace blades frequently to get cleaner results).
-   And an X-Acto knife for detailed edges and precise corners.

If you have access to a laser cutter, you can also cut all the parts or use an online laser-cutting service. 

<img width="250" src="images/1796500801334.jpg" />
<img width="250" src="images/IMG_20261206_163136.jpg" />
<img width="250" src="images/IMG_20261206_171313.jpg" />


### 3. Gluing the Assembly
Wood glue (PVA) is cheap and works perfectly for grey cardboard. 
1. Paint the glue onto the surface using a brush for an even coat.
2. Align the layers carefully.
3. Place a heavy book on top or use clamps to hold it flat. **Do not apply too much pressure**, as this can warp the cardboard and make the fit of the parts harder. 
*(Optional: You can dye the wood glue black before applying to ensure perfect light-tightness, though this is overkill).*

<img width="350" src="images/1796500801231.jpg" />
<img width="350" src="images/be3dbe97-3e83-4071-aa85-ba86a561b4f0.jpg" />


### 4. Making the Bellows
The bellows are made from thick black Canson paper (I used 170g).

1. Generate your bellows pattern using quotation from the bellow_quotation.txt. (I used the calculator at [apenasimagens.com](https://apenasimagens.com/en/bellows-project-tailor-made-for-you/), it costs 25,00 BRL (≈€4.50) and provides a custom pattern) (or just get the pre-sliced bellow if building the pre-exported files).
2. Slice the pattern into multiple A4 sheets, print them, and tape them together.
3. Tape the pattern over your black paper and trace the folding lines using a ballpoint pen. **Press lightly**, just enough to score the paper without tearing it. (If the pattern is larger than your paper, glue multiple sheets together).
4. Cut out the exterior shape. 
5. Glue the ends of the sheet to form a tube, and begin carefully folding the ridges along your scored lines.

<img width="250" src="images/IMG_20260626_151021.jpg" />
<img width="320" src="images/IMG_20260626_154653.jpg" />
<img width="320" src="images/IMG_20260626_161644.jpg" />
<img width="320" src="images/1796500801432.jpg" />
<img width="320" src="images/IMG_20260626_173047.jpg" />

6. Glue the bellows to the front and rear standards using wood glue, then seal the edges with black electrical tape to prevent any light leaks between the standards and the bellows.



(photo du joint)

### 5. Making the Ground Glass
The easiest way is to use tracing paper, but because it's so flimsy, it will not be perfectly flat, so the focusing could be off.

Another way is to buy a transparent acrylic sheet that you cut and grind yourself. I personally grind mine with residue from a knife sharpening stone mixed with water.

Glass could also be used, though it's maybe overkill for the project.

One thing to keep in mind: the film plane is located at the red part in the image, so the tracing paper needs to be glued there, and the ground face of the acrylic plate needs to be glued against it.
Also, it's a good idea to add a notch on each corner to look through to see if the whole film is covered by the lens.

<img width="320" src="images/Capture d'écran 2026-12-05 230417.jpg" />
<img width="220" src="images/1796484515645602.jpg" />


### 6. Attaching tripod plates
The plate can be harvested from multiple sources: a flash plate, a broken camera, etc.

Before gluing, you need to locate where the hole will be and dig a hole underneath it in the cardboard so the tripod screw can screw completely into the plate.

To glue it in place, I like using epoxy glue, but be careful not to put any near the hole.

<img width="220" src="images/1796484515555.jpg" />
<img width="220" src="images/1796484515579.jpg" />

### 7. Finishing touches 

As grey cardboard will fray over time, particularly on sliding parts, I recommend beveling them and putting a little piece of tape on the edges (especially on the dark slide, dark slide lock, and all locking bar tips). This smooths the closing movement.

<img width="220" src="images/IMG_20261206_190425.jpg" />
<img width="220" src="images/IMG_20261206_190445.jpg" />

Also, the holes of the dark slide locking mechanism could need adjustment by lightly enlarging them with an X-Acto knife.

## Using Grey-slice

### Durability & Storage
Because the camera is made of paper and cardboard, it is not weather-sealed and must be stored in a relatively dry environment. However, its material makes it easy to repair, patch, or reglue if damaged.

### Transport 
The bellows make the camera relatively compact when folded and with a mini tripod, the 6/18cm version can fit in a small camera bag;
even the ULF version, like 20/50cm, can fit in a big bag, with the tripod on the side, and other accessories in a small bag.

<img width="320" src="images/1796484515455.jpg" />
<img width="320" src="images/1796484515402.jpg" />

<img width="420" src="prototype\20_50_cm/1796484515356.jpg" />
<img width="300" src="prototype\20_50_cm/1796484515378.jpg" />
 


### Lens recommendations ### 
Commercial lenses that cover the 188mm film diagonal (for the 6/17.8cm version) can be quite expensive, and DIY alternatives can offer quite interesting results (and cheap!).

#### - Pinhole ####
The absolute simplest and cheapest one is just a pinhole (you can get more info at https://mrpinhole.com/calcpinh.php).
(Be aware that the f-stop will change depending on the bellows extension.)

#### - Simple lens #### 
A simple bi-convex lens is very cheap and works very well (but not sharp at all).

#### - Achromatic lens ####
An achromatic lens is 2 lenses glued together; it's a very common design made to correct for chromatic aberration.


### Film Recommendations
Because the camera currently relies on a lens cap instead of a mechanical shutter (for now), exposure times need to be long. So a very low ISO is helpful.

I mostly use photo paper developed in reversal chemistry (potassium permanganate + sulfuric acid bleach from [this recipe](https://www.35mmc.com/14/02/2024/the-black-and-white-paper-reversal-process/)); this gives a very nice way to present and frame the picture that was directly in the camera.

As for the use of 120 film, I haven't planned yet to build a film holder that can advance the film, so you need to cut it into sections and shoot them one by one (or build one yourself !!).


Here are some scans :


- Unde-dev photo paper dev as posi (DIY lens)

<img width="900" src="images\scans\scan_failed_dev_1.jpg" />


- Paper dev as positive (135mm commercial lens) (bad scan)

<img width="700" src="images\scans\posi_scan.jpeg" />


- Solarigraphy (DIY lens)

<img width="700" src="images\scans\solarigraphie.jpg" />

-35mm Ilford SFX taped in place,
<img width="700" src="images\scans\blablab Ilford blabla" />






My Social: 

IG : [@labodugo](https://www.instagram.com/labodugo?bqrl=YXlkNXluaDJvMTBq)

Reddit: [u/autruchedor](https://www.reddit.com/u/autruchedor/s/Nh3hz6bo4m)

mail: labodugo@proton.me
