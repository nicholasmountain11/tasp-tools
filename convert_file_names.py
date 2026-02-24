"""Script to convert files in the format 0x<000000> to <decimal translation>-<page number in Cotton Julius manuscript>"""

import os

images_dir = './lives-of-saints-images/images'


files = os.listdir(images_dir)


# for name in files:
#     try:
#         hex_value = os.path.splitext(name)[0] # grab hex value from file name
#         decimal_translation = int([]) # convert to decimal
#         page_number = (decimal_translation - 11) // 2 # convert page to page number - manuscript starts at 13th image
#         page_title = f"{decimal_translation:0{3}d}-{page_number}{'r' if decimal_translation % 2 else 'v'}.jpg" # add 'r' or 'v' and '.jpg' to end of page number
#         file_name = f"{images_dir}/{page_title}" # get full path for file
#         os.rename(f"{images_dir}/{name}", file_name) # rename source files
#     except Exception as e:
#         print(e)

"""Oops... looks like the manuscript actually starts at the 9th image. Convert all images back by 4 pages"""

numbers = []

for name in files:
    try:
        number = int(name[:3])
        page_number = (number - 7) // 2
        page_title = f"{number:0{3}d}-{page_number}{'r' if number % 2 else 'v'}.jpg" if page_number > 0 else f"{number:0{3}d}.jpg"
        file_name = f"{images_dir}/{page_title}"
        os.rename(f"{images_dir}/{name}", file_name)
        
    except Exception as e:
        print(e)
    


    