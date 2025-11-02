from PIL import Image


image_monro = Image.open('monro.jpg')
red, green, blue = image_monro.split()
del_pxl = 80
coordinates_left = (del_pxl, 0, red.width, red.height)
coordinates_right = (0, 0, red.width - del_pxl, red.height)
coordinates_mid = (del_pxl / 2, 0, red.width - (del_pxl / 2), red.height)

red_left = red.crop(coordinates_left)
red_mid = red.crop(coordinates_mid)
red_new = Image.blend(red_mid, red_left, 0.6)

blue_right = blue.crop(coordinates_right)
blue_mid = blue.crop(coordinates_mid)
blue_new = Image.blend(blue_mid, blue_right, 0.6)

green_mid = green.crop(coordinates_mid)
img_color_new = red_new, green_mid, blue_new
image_monro_new = Image.merge('RGB', img_color_new)
image_monro_new.save('monro_NEW.jpg')
image_monro_new.thumbnail((80, 80))
image_monro_new.save('monro_AVATAR.jpg')