from PIL import Image
import numpy as np
def color_to_grayscale(image: list) -> list:
    """
    Returns the luminance value of every RGB pixel.
    """
    
    rgb_matrix = np.array(image)

    r_colour = rgb_matrix[:,:,0]
    g_colour = rgb_matrix[:,:,1]
    b_colour = rgb_matrix[:,:,2]

    return ((0.299 * r_colour ) + (0.587 * g_colour)  + (0.114 * b_colour) )