import os
import subprocess
from solid2 import *


# If you want to cut by hand, you can use https://materlogic.com/en/dxf-viewer to measure each segment of the DXF file (only works with DXF export) or choose .pdf to print templates at scale.



# File format can be ".svg", ".dxf", or ".pdf"
file_format = ".pdf"
# previs = True to generate a .scad file to view the model in OpenSCAD; previs = False to export as the selected file type
previs = False
# Location of openscad.exe !!! only use slash "/"  using antislash "\"  will do an error, pdf export will only work in 2025.08.17 or later
openscad_path = "D:/Programmes/openszcad 2026/OpenSCAD/openscad.exe"

# All measurements are in mm
film_height = 60
film_length = 178
wall_thickness = 10
sheet_thickness = 3
lens_plate_hole_diameter = 40
bypass_hole_too_big = False
# Margins and tolerances are on each side
margin_film = 10
tolerance_between_parts = 1
tolerance_fine = 0.25

# Custom front standard size


# bellow_margin is the distance between the bellows and the outer/inner edge of the piece
# 0 means the bellows sit flush with the edge when glued; if too large, it becomes impractical or impossible (negative pleats with) 
# wall_thickness/4 is a good base that scale with any size 
bellows_margin = wall_thickness/4



# Pre-calculation
wall_thickness += wall_thickness
margin_film += margin_film
tolerance_between_parts += tolerance_between_parts
tolerance_fine += tolerance_fine
lens_plate_hole_diameter = lens_plate_hole_diameter/2
bellows_margin += bellows_margin

# Lens plate diameter calculation
if lens_plate_hole_diameter*2 > film_height + margin_film + wall_thickness and bypass_hole_too_big == False:
    print("Hole too big")
    hole_too_big = True
else:
   hole_too_big = False


# PDF additional arguments

if file_format == ".pdf":
   pdf_additional_arguments = ["-O", "export-pdf/orientation=auto", "-O", "export-pdf/paper-size=a4"]

else:
   pdf_additional_arguments = []



        # FILM HOLDER


# FH1, bottom
FH_1_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Film_Holder"
FH_1_file = "/Film_holder_1"
FH_1 = (
square(film_length + margin_film + wall_thickness + wall_thickness - tolerance_between_parts , film_height + margin_film + wall_thickness + wall_thickness - tolerance_between_parts, center=True ) 
# slide lock
- square(film_length + margin_film + wall_thickness + (wall_thickness/2), sheet_thickness + tolerance_fine, center=True).forward((film_height + margin_film + (wall_thickness/2)-(tolerance_between_parts/2))/2)
+ square(film_length + margin_film + (wall_thickness/2) - tolerance_between_parts,sheet_thickness + (wall_thickness/8), center=True)
.forward((film_height + margin_film + (wall_thickness/2)-(tolerance_between_parts/2))/2)
)

# FH2, spacer
FH_2_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Film_Holder"
FH_2_file = "/Film_holder_2"
FH_2 = (
  square(film_length + margin_film + wall_thickness + wall_thickness - tolerance_between_parts , film_height + margin_film + wall_thickness + wall_thickness - tolerance_between_parts, center=True ) 
- square(film_length + margin_film, film_height + margin_film, center=True) 
# slide lock
- square(film_length + margin_film + wall_thickness + (wall_thickness/2), sheet_thickness + tolerance_fine, center=True).forward((film_height + margin_film + (wall_thickness/2)-(tolerance_between_parts/2))/2)
+ square(film_length + margin_film + (wall_thickness/2) - tolerance_between_parts,sheet_thickness + (wall_thickness/8), center=True)
.forward((film_height + margin_film + (wall_thickness/2)-(tolerance_between_parts/2))/2)
).up(1)

# FH3, dark slide enclosure
FH_3_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Film_Holder"
FH_3_file = "/Film_holder_3"
FH_3 = (square(film_length + margin_film + wall_thickness + wall_thickness - tolerance_between_parts , film_height + margin_film + wall_thickness + wall_thickness - tolerance_between_parts, center=True )
- square(film_length + margin_film + wall_thickness, film_height + margin_film + wall_thickness + wall_thickness, center=True).forward(wall_thickness/2)
# slide lock
- square(film_length + margin_film + wall_thickness + (wall_thickness/2), sheet_thickness + tolerance_fine, center=True).forward((film_height + margin_film + (wall_thickness/2)-(tolerance_between_parts/2))/2)
).up(2)

# FH4, top
FH_4_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Film_Holder"
FH_4_file = "/Film_holder_4"
FH_4 = (
  square(film_length + margin_film + wall_thickness + wall_thickness - tolerance_between_parts , film_height + margin_film + wall_thickness + wall_thickness - tolerance_between_parts, center=True ) 
- square(film_length + margin_film, film_height + margin_film, center=True)
    # slide lock
- square(film_length + margin_film + wall_thickness + (wall_thickness/2), sheet_thickness + tolerance_fine, center=True).forward((film_height + margin_film + (wall_thickness/2)-(tolerance_between_parts/2))/2)
+ square(film_length + margin_film + (wall_thickness/2) - tolerance_between_parts,sheet_thickness + (wall_thickness/8), center=True)
.forward((film_height + margin_film + (wall_thickness/2)-(tolerance_between_parts/2))/2)
).up(3)

# FH5, seal
FH_5_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Film_Holder"
FH_5_file = "/Film_holder_5"
FH_5 = (square(film_length + margin_film + wall_thickness - tolerance_between_parts , film_height + margin_film + wall_thickness - tolerance_between_parts, center=True ) -
square(film_length + margin_film, film_height + margin_film, center=True)).up(4)

# FH6, dark slide
FH_6_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Film_Holder"
FH_6_file = "/Dark_slide"
FH_6 = ( 
square(film_length + margin_film + wall_thickness - tolerance_fine, film_height + margin_film + wall_thickness - tolerance_fine + 30)
.left((film_length + margin_film + wall_thickness - tolerance_fine)/2).back((film_height + margin_film + wall_thickness - tolerance_fine)/2)
    # slide lock
- square(film_length + margin_film + wall_thickness + (wall_thickness/2), sheet_thickness + tolerance_fine, center=True).back((film_height + margin_film + (wall_thickness/2)-(tolerance_fine/2))/2)
- square(film_length + margin_film + wall_thickness + (wall_thickness/2), sheet_thickness + tolerance_fine, center=True).forward((film_height + margin_film + (wall_thickness/2)-(tolerance_between_parts/2))/2)
+ square(film_length + margin_film + (wall_thickness/2) - tolerance_between_parts, film_height + margin_film + wall_thickness - tolerance_fine + 30)
.left((film_length + margin_film + (wall_thickness/2) - tolerance_between_parts)/2).back((film_height + margin_film + wall_thickness - tolerance_fine)/2)
).up(2)

# FH7, slide lock
FH_7_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Film_Holder"
FH_7_file = "/Slide_lock_1"
FH_7 = (
  square(film_length + margin_film + wall_thickness + (wall_thickness/2) - tolerance_between_parts, (sheet_thickness*6))
 .left((film_length + margin_film + wall_thickness + (wall_thickness/2) - tolerance_between_parts)/2)
- square(film_length + margin_film + (wall_thickness/2) , (sheet_thickness*5))
 .left((film_length + margin_film + (wall_thickness/2))/2).back(sheet_thickness)
).up(3)

# FH8, slide lock handle
FH_8_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Film_Holder"
FH_8_file = "/Slide_lock_2"
FH_8 = (
  square(film_length + margin_film + wall_thickness + (wall_thickness/2) - tolerance_between_parts, (sheet_thickness*2))
 .left((film_length + margin_film + wall_thickness + (wall_thickness/2) - tolerance_between_parts)/2).forward(sheet_thickness*4)
).up(4)


# FH7P, slide lock PREVIEW (with offset)
FH_7_P = (
  square(film_length + margin_film + wall_thickness + (wall_thickness/2) - tolerance_between_parts, (sheet_thickness*6))
 .left((film_length + margin_film + wall_thickness + (wall_thickness/2) - tolerance_between_parts)/2)
- square(film_length + margin_film + (wall_thickness/2) , (sheet_thickness*5))
 .left((film_length + margin_film + (wall_thickness/2))/2).back(sheet_thickness)
).up(3).forward(film_height*1.5)

# FH8P, slide lock handle PREVIEW (with offset)
FH_8_P = (
  square(film_length + margin_film + wall_thickness + (wall_thickness/2) - tolerance_between_parts, (sheet_thickness*2))
 .left((film_length + margin_film + wall_thickness + (wall_thickness/2) - tolerance_between_parts)/2).forward(sheet_thickness*4)
).up(4).forward(film_height*1.5)


        # REAR STANDARD


# RS1, bottom
RS_1_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Rear_Standard"
RS_1_file = "/Rear_Standard_1"
RS_1 = (
  square(film_length + margin_film + (wall_thickness*3), film_height + margin_film + (wall_thickness*3), center=True)
- square(film_length + margin_film + (wall_thickness*2), film_height + margin_film + (wall_thickness*2), center=True)
- square(film_length + margin_film + wall_thickness + tolerance_between_parts, wall_thickness, center=True).forward((film_height + margin_film + (wall_thickness*2.5))/2)
).down(2)

# RS2_a, rod slot
RS_2_a_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Rear_Standard"
RS_2_a_file = "/Rear_Standard_2_a"
RS_2_a = (
  square(film_length + margin_film + (wall_thickness*3), wall_thickness/2, center=True).back((film_height + margin_film + (wall_thickness*2.5))/2)
).down(1)

# RS2_b, rod slot
RS_2_b_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Rear_Standard"
RS_2_b_file = "/Rear_Standard_2_b"
RS_2_b = (
  square(wall_thickness/2, film_height + margin_film + wall_thickness - tolerance_between_parts, center=True).left((film_length + margin_film + (wall_thickness*2.5))/2)
).down(1)

# RS2_c, rod slot
RS_2_c_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Rear_Standard"
RS_2_c_file = "/Rear_Standard_2_c"
RS_2_c = (
  square(wall_thickness/2, film_height + margin_film + wall_thickness - tolerance_between_parts, center=True).right((film_length + margin_film + (wall_thickness*2.5))/2)
).down(1)

# RS2_d, rod slot
RS_2_d_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Rear_Standard"
RS_2_d_file = "/Rear_Standard_2_d"
RS_2_d = (
  square(film_length + margin_film + (wall_thickness*3), wall_thickness/2, center=True).forward((film_height + margin_film + (wall_thickness*2.5))/2)
-   square(film_length + margin_film + (wall_thickness*3), wall_thickness, center=True).forward((film_height + margin_film + (wall_thickness*2.5))/2).left(wall_thickness - (tolerance_between_parts)/2)
).down(1)

# RS2_e, rod slot
RS_2_e_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Rear_Standard"
RS_2_e_file = "/Rear_Standard_2_e"
RS_2_e = (
  square(film_length + margin_film + (wall_thickness*3), wall_thickness/2, center=True).forward((film_height + margin_film + (wall_thickness*2.5))/2)
-   square(film_length + margin_film + (wall_thickness*3), wall_thickness, center=True).forward((film_height + margin_film + (wall_thickness*2.5))/2).right(wall_thickness - (tolerance_between_parts)/2)
).down(1)

# RS3
RS_3_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Rear_Standard"
RS_3_file = "/Rear_Standard_3"
RS_3 = RS_1.up(2)

# RS4
RS_4_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Rear_Standard"
RS_4_file = "/Rear_Standard_4"
RS_4 = RS_1.up(3)

# RS5
RS_5_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Rear_Standard"
RS_5_file = "/Rear_Standard_5"
RS_5 = RS_1.up(4)

# RS6
RS_6_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Rear_Standard"
RS_6_file = "/Rear_Standard_6"
RS_6 = (
  square(film_length + margin_film + (wall_thickness*3), film_height + margin_film + (wall_thickness*3), center=True)
- square(film_length + margin_film + (wall_thickness*2), film_height + margin_film + (wall_thickness*2), center=True)
).up(3)

# RS7
RS_7_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Rear_Standard"
RS_7_file = "/Rear_Standard_7"
RS_7 = (
  square(film_length + margin_film + (wall_thickness*3), film_height + margin_film + (wall_thickness*3), center=True)
- square(film_length + margin_film + (wall_thickness), film_height + margin_film + (wall_thickness), center=True)
).up(4)

# RS8
RS_8_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Rear_Standard"
RS_8_file = "/Rear_Standard_8"
RS_8 = (
  square(film_length + margin_film + (wall_thickness*3), film_height + margin_film + (wall_thickness*3), center=True)
- square(film_length + margin_film , film_height + margin_film, center=True)
).up(5)

# RS9_a, rod
RS_9_a_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Rear_Standard"
RS_9_a_file = "/Rod_Lock_1_a"
RS_9_a = (
  square(film_length + margin_film + (wall_thickness*3) + (wall_thickness/2), wall_thickness/2, center=True)
  .forward((film_height + margin_film + (wall_thickness*1.5)-(tolerance_between_parts/2))/2).left(wall_thickness/4)
).down(1)

# RS9_b, rod
RS_9_b_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Rear_Standard"
RS_9_b_file = "/Rod_Lock_1_b"
RS_9_b = RS_9_a.back((film_height + margin_film + (wall_thickness*1.5)-(tolerance_between_parts/2)))

# RS10_a, rod handle
RS_10_a_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Rear_Standard"
RS_10_a_file = "/Rod_Lock_2_a"
RS_10_a = (
  square(wall_thickness/2, wall_thickness/2, center=True)
.left((film_length + margin_film + (wall_thickness*3) + (wall_thickness/2))/2)
.forward((film_height + margin_film + (wall_thickness*1.5)-(tolerance_between_parts/2))/2)
)

# RS10_b, rod handle
RS_10_b_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Rear_Standard"
RS_10_b_file = "/Rod_Lock_2_b"
RS_10_b = RS_10_a.back((film_height + margin_film + (wall_thickness*1.5)-(tolerance_between_parts/2)))




        # FRONT STANDARD


# FS_1
FS_1_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Front_Standard"
FS_1_file = "/Front_Standard_1"
FS_1 = (
  square(film_height + margin_film + (wall_thickness*3), center=True)
- square(film_height + margin_film + wall_thickness, center=True)
).up(50)

# FS_2
FS_2_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Front_Standard"
FS_2_file = "/Front_Standard_2"
FS_2 = (
  square(film_height + margin_film + (wall_thickness*3), center=True)
- square(film_height + margin_film + (wall_thickness*2), center=True)
).up(51)

# FS_3_a, rod slot
FS_3_a_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Front_Standard"
FS_3_a_file = "/Front_Standard_3_a"
FS_3_a = (
  square(film_height + margin_film + (wall_thickness*3), wall_thickness/2, center=True).back((film_height + margin_film + (wall_thickness*2.5))/2)
).up(52)

# FS_3_b, rod slot
FS_3_b_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Front_Standard"
FS_3_b_file = "/Front_Standard_3_b"
FS_3_b = (
  square(wall_thickness/2, film_height + margin_film + wall_thickness - tolerance_between_parts, center=True).left((film_height + margin_film + (wall_thickness*2.5))/2)
).up(52)

# FS_3_c, rod slot
FS_3_c_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Front_Standard"
FS_3_c_file = "/Front_Standard_3_c"
FS_3_c = (
  square(wall_thickness/2, film_height + margin_film + wall_thickness - tolerance_between_parts, center=True).right((film_height + margin_film + (wall_thickness*2.5))/2)
).up(52)

# FS_3_d, rod slot
FS_3_d_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Front_Standard"
FS_3_d_file = "/Front_Standard_3_d"
FS_3_d = (
  square(film_height + margin_film + (wall_thickness*3), wall_thickness/2, center=True).forward((film_height + margin_film + (wall_thickness*2.5))/2)
).up(52)

# FS4
FS_4_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Front_Standard"
FS_4_file = "/Front_Standard_4"
FS_4 = (
  square(film_height + margin_film + (wall_thickness*3), center=True)
- square(film_height + margin_film + (wall_thickness*2), center=True)
).up(53)

# FS5
FS_5_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Front_Standard"
FS_5_file = "/Front_Standard_5"
FS_5 = (
  square(film_height + margin_film + (wall_thickness*3), wall_thickness/2, center=True).back((film_height + margin_film + (wall_thickness*2.5))/2)
).up(54)

# FS6
FS_6_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Front_Standard"
FS_6_file = "/Front_Standard_6"
FS_6 = (
  square(film_height + margin_film + (wall_thickness*3), wall_thickness/2, center=True).back((film_height + margin_film + (wall_thickness*2.5))/2)
).up(55)

# FS7_a, rod
FS_7_a_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Front_Standard"
FS_7_a_file = "/Rod_Lock_1_a"
FS_7_a = (
  square(film_height + margin_film + (wall_thickness*3) + (wall_thickness/2), wall_thickness/2, center=True)
  .forward((film_height + margin_film + (wall_thickness*1.5)-(tolerance_between_parts/2))/2).left(wall_thickness/4)
).up(52)

# FS7_b, rod
FS_7_b_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Front_Standard"
FS_7_b_file = "/Rod_Lock_1_b"
FS_7_b = FS_7_a.back((film_height + margin_film + (wall_thickness*1.5)-(tolerance_between_parts/2)))

# FS8_a, rod handle
FS_8_a_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Front_Standard"
FS_8_a_file = "/Rod_Lock_2_a"
FS_8_a = (
  square(wall_thickness/2, wall_thickness/2, center=True)
.left((film_height + margin_film + (wall_thickness*3) + (wall_thickness/2))/2)
.forward((film_height + margin_film + (wall_thickness*1.5)-(tolerance_between_parts/2))/2)
).up(53)

# FS_8_b, rod handle
FS_8_b_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Front_Standard"
FS_8_b_file = "/Rod_Lock_2_b"
FS_8_b = FS_8_a.back((film_height + margin_film + (wall_thickness*1.5)-(tolerance_between_parts/2)))

# FS_9, lens plate
FS_9_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Front_Standard"
FS_9_file = "/lens_plate"
if hole_too_big != True:
  FS_9 = (  
     square(film_height + margin_film + (wall_thickness*2) - tolerance_between_parts, center=True)
     -circle(lens_plate_hole_diameter)
  ).up(51)
else:
  FS_9 = (  
  square(film_height + margin_film + (wall_thickness*2) - tolerance_between_parts, center=True)
  -text(text= "hole too big",size=film_height/8, halign="center", valign="center")
  ).up(51)

    




# Ground Glass

# GG 1
GG_1_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Ground_Glass"
GG_1_file = "/Ground_Glass_1"
GG_1 = ( 
  square(film_length + margin_film + wall_thickness + wall_thickness - tolerance_between_parts , film_height + margin_film + wall_thickness + wall_thickness - tolerance_between_parts, center=True ) 
- square(film_length + margin_film + wall_thickness, film_height + margin_film + wall_thickness, center=True ) 
)

# GG 2
GG_2_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Ground_Glass"
GG_2_file = "/Ground_Glass_2"
GG_2 = ( 
  square(film_length + margin_film + wall_thickness + wall_thickness - tolerance_between_parts , film_height + margin_film + wall_thickness + wall_thickness - tolerance_between_parts, center=True ) 
- square(film_length + margin_film, film_height + margin_film, center=True ) 
).up(1)

# GG 3_a
GG_3_a_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Ground_Glass"
GG_3_a_file = "/Ground_Glass_3_a"
GG_3_a = ( 
   square(film_length + margin_film , wall_thickness/2, center=True)
).up(2).back((film_height + margin_film + wall_thickness)/2)

# GG 3_b
GG_3_b_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Ground_Glass"
GG_3_b_file = "/Ground_Glass_3_b"
GG_3_b = ( 
   square(film_length + margin_film , wall_thickness/2, center=True)
).up(2).forward((film_height + margin_film + wall_thickness)/2)

# GG 4_a
GG_4_a_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Ground_Glass"
GG_4_a_file = "/Ground_Glass_4_a"
GG_4_a = ( 
   GG_3_a
).up(1)

# GG 4_b
GG_4_b_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Ground_Glass"
GG_4_b_file = "/Ground_Glass_4_b"
GG_4_b = ( 
   GG_3_b
).up(1)

# GG 5
GG_5_path = "./export" + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/Ground_Glass"
GG_5_file = "/Glass_size"
GG_5 = ( 
   square(film_length + margin_film + wall_thickness - tolerance_between_parts, film_height + margin_film + wall_thickness - tolerance_between_parts, center=True ) 
)




liste_des_formes = [
                    # Film holder
                    {"path": FH_1_path, "nom": FH_1_file, "geometrie": FH_1},
                    {"path": FH_2_path, "nom": FH_2_file, "geometrie": FH_2},
                    {"path": FH_3_path, "nom": FH_3_file, "geometrie": FH_3},
                    {"path": FH_4_path, "nom": FH_4_file, "geometrie": FH_4},
                    {"path": FH_5_path, "nom": FH_5_file, "geometrie": FH_5},
                    {"path": FH_6_path, "nom": FH_6_file, "geometrie": FH_6},
                    {"path": FH_7_path, "nom": FH_7_file, "geometrie": FH_7},
                    {"path": FH_8_path, "nom": FH_8_file, "geometrie": FH_8},

                    # Rear standard
                    {"path": RS_1_path, "nom": RS_1_file, "geometrie": RS_1},
                    {"path": RS_2_a_path, "nom": RS_2_a_file, "geometrie": RS_2_a},
                    {"path": RS_2_b_path, "nom": RS_2_b_file, "geometrie": RS_2_b},
                    {"path": RS_2_c_path, "nom": RS_2_c_file, "geometrie": RS_2_c},
                    {"path": RS_2_d_path, "nom": RS_2_d_file, "geometrie": RS_2_d},
                    {"path": RS_2_e_path, "nom": RS_2_e_file, "geometrie": RS_2_e},
                    {"path": RS_3_path, "nom": RS_3_file, "geometrie": RS_3},
                    {"path": RS_4_path, "nom": RS_4_file, "geometrie": RS_4},
                    {"path": RS_5_path, "nom": RS_5_file, "geometrie": RS_5},
                    {"path": RS_6_path, "nom": RS_6_file, "geometrie": RS_6},
                    {"path": RS_7_path, "nom": RS_7_file, "geometrie": RS_7},
                    {"path": RS_8_path, "nom": RS_8_file, "geometrie": RS_8},
                    {"path": RS_9_a_path, "nom": RS_9_a_file, "geometrie": RS_9_a},
                    {"path": RS_9_b_path, "nom": RS_9_b_file, "geometrie": RS_9_b},
                    {"path": RS_10_a_path, "nom": RS_10_a_file, "geometrie": RS_10_a},
                    {"path": RS_10_b_path, "nom": RS_10_b_file, "geometrie": RS_10_b},

                    # Front standard
                    {"path": FS_1_path, "nom": FS_1_file, "geometrie": FS_1},
                    {"path": FS_2_path, "nom": FS_2_file, "geometrie": FS_2},
                    {"path": FS_3_a_path, "nom": FS_3_a_file, "geometrie": FS_3_a},
                    {"path": FS_3_b_path, "nom": FS_3_b_file, "geometrie": FS_3_b},
                    {"path": FS_3_c_path, "nom": FS_3_c_file, "geometrie": FS_3_c},
                    {"path": FS_3_d_path, "nom": FS_3_d_file, "geometrie": FS_3_d},
                    {"path": FS_4_path, "nom": FS_4_file, "geometrie": FS_4},
                    {"path": FS_5_path, "nom": FS_5_file, "geometrie": FS_5},
                    {"path": FS_6_path, "nom": FS_6_file, "geometrie": FS_6},
                    {"path": FS_7_a_path, "nom": FS_7_a_file, "geometrie": FS_7_a},
                    {"path": FS_7_b_path, "nom": FS_7_b_file, "geometrie": FS_7_b},
                    {"path": FS_8_a_path, "nom": FS_8_a_file, "geometrie": FS_8_a},
                    {"path": FS_8_b_path, "nom": FS_8_b_file, "geometrie": FS_8_b},
                    {"path": FS_9_path, "nom": FS_9_file, "geometrie": FS_9},

                    # Ground glass
                    {"path": GG_1_path, "nom": GG_1_file, "geometrie": GG_1},
                    {"path": GG_2_path, "nom": GG_2_file, "geometrie": GG_2},
                    {"path": GG_3_a_path, "nom": GG_3_a_file, "geometrie": GG_3_a},
                    {"path": GG_3_b_path, "nom": GG_3_b_file, "geometrie": GG_3_b},
                    {"path": GG_4_a_path, "nom": GG_4_a_file, "geometrie": GG_4_a},
                    {"path": GG_4_b_path, "nom": GG_4_b_file, "geometrie": GG_4_b},
                    {"path": GG_5_path, "nom": GG_5_file, "geometrie": GG_5},



                    ]



if previs == False:
    for i in liste_des_formes:


        # Create the .scad file for the part
        scad_render_to_file(i["geometrie"], 'tempo.scad')
        print("Temporary file created")
        
        # Create the export destination folder
        os.makedirs(i["path"], exist_ok = True)
        print("Folder created")
       
        # Export the part from the temporary file
        subprocess.run([openscad_path, "-o", i["path"] + i["nom"]+ file_format, *pdf_additional_arguments , "tempo.scad"])
        print("Exported successfully")

        # Delete the temporary file
        os.remove("tempo.scad")
        print("Temporary file removed")


      # create bellow quotation .txt
    with open( './export' + file_format.replace(".", "_") + "_" + str(film_height) + "_" + str(film_length) + "/bellow_quotation_and_camera_parameters.txt", "w") as file:
          file.write(f"""https://apenasimagens.com/en/bellows-project-tailor-made-for-you/

Fh = {film_height + margin_film + wall_thickness + bellows_margin}
Fw = {film_length + margin_film + wall_thickness + bellows_margin}

Lh = {film_height + margin_film + wall_thickness + bellows_margin}
Lw = {film_height + margin_film + wall_thickness + bellows_margin}

Ft = {((film_length + margin_film + (wall_thickness*3) - bellows_margin) - (film_length + margin_film + bellows_margin))/2}
Lt = {((film_height + margin_film + (wall_thickness*3) - bellows_margin) - (film_height + margin_film + wall_thickness + bellows_margin))/2}
Bt = {((((film_length + margin_film + (wall_thickness*3) - bellows_margin) - (film_length + margin_film + bellows_margin))/2)
       +(((film_height + margin_film + (wall_thickness*3) - bellows_margin) - (film_height + margin_film + wall_thickness + bellows_margin))/2))/2}

film_height = {film_height}
film_length = {film_length}
wall_thickness = {wall_thickness/2}
sheet_thickness = {sheet_thickness}
lens_plate_hole_diameter = {lens_plate_hole_diameter/2}
bypass_hole_too_big = {bypass_hole_too_big}
margin_film = {margin_film/2}
tolerance_between_parts = {tolerance_between_parts/2}
tolerance_fine = {tolerance_fine/2}
bellows_margin = {bellows_margin/2}

                """)        

else:
   geometrie_previs = (
   # "cube(0)" allows commenting out any line below with # to hide it in preview
 
    cube(0)

          # Film holder
    +FH_1.color("#b734d8ff")  # bottom (film plane)
    +FH_2.color("#da74f3ff")  # spacer
    +FH_3.color("#b734d8ff")  # dark slide enclosure
    +FH_4.color("#da74f3ff")  # top
    +FH_5.color("#b734d8ff")  # seal
    +FH_6.color("#3234ccff")  # dark slide
    +FH_7_P.color("#b734d8ff")  # slide lock (preview)
    +FH_8_P.color("#da74f3ff")  # slide lock handle (preview)

         # Rear standard
    +RS_1.color("#c3e93aff")  # bottom
    +RS_2_a.color("#90a546ff")  # rod slot
    +RS_2_b.color("#90a546ff")
    +RS_2_c.color("#90a546ff") 
    +RS_2_d.color("#90a546ff")
    +RS_2_e.color("#90a546ff")
    +RS_3.color("#c3e93aff")
    +RS_4.color("#90a546ff")
    +RS_5.color("#c3e93aff")
    +RS_6.color("#90a546ff")
    +RS_7.color("#c3e93aff")
    +RS_8.color("#90a546ff")  # bellows interface
    +RS_9_a.color("#657235ff") # rod
    #+RS_9_b.color("#657235ff")
    +RS_10_a.color("#7f8b50ff")
    +RS_10_b.color("#7f8b50ff")

            # Front standard
    +FS_1.color("#be5f3aff")    # back
    +FS_2.color("#db8360ff")
    +FS_3_a.color("#be5f3aff")  # rod slot
    +FS_3_b.color("#be5f3aff")
    +FS_3_c.color("#be5f3aff")
    +FS_3_d.color("#be5f3aff")
    +FS_4.color("#db8360ff")     # top
    +FS_5.color("#be5f3aff")     # thickener
    +FS_6.color("#db8360ff")     # thickener
    +FS_7_a.color("#657235ff")   # rods
    +FS_7_b.color("#657235ff")
    +FS_8_a.color("#7f8b50ff")
    +FS_8_b.color("#7f8b50ff")
    +FS_9.color("#2a37adff")     # lens plate


         # Ground Glass

    #+GG_1.color("#2aad33ff") # ground glass side
    #+GG_2.color("#1f5a23ff") 
    #+GG_3_a.color("#2aad33ff")
    #+GG_3_b.color("#2aad33ff")
    #+GG_4_a.color("#1f5a23ff") # top
    #+GG_4_b.color("#1f5a23ff") # top
    #+GG_5.color("#2a37adff") # glass size
    

                        )




   scad_render_to_file(geometrie_previs, "previs.scad")


print("Done")