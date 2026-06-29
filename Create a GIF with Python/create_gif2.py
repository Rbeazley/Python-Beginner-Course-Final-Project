import imageio.v3 as iio

transformations = ["goku-base.jpg", "goku-ssj.jpg", "goku-ssj2.jpg"]

images = []

for stages in transformations:
    images.append(iio.imread(stages))

iio.imwrite('gokutransforms.gif', images, duration = 500, loop = 0)