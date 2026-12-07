import product_utils
from product_utils import apply_discount
from product_utils import format_price as fmt

print(product_utils.format_price(1000))
print(apply_discount(1000, 10))
print(fmt(950.456))


"""
# import product_utils loads the whole module(file). You then use its contents through the
 module name: product_utils.format_price(...).
 Java: import com.shop.ProductUtils; then ProductUtils.formatPrice(...).
 
# from product_utils import apply_discount pulls one name directly into your file, so you
 call apply_discount(...) with no prefix.
 
# from product_utils import format_price as fmt imports under a different name, which is
 common for long names. You'll see this later as import numpy as np.
 
# The print("product_utils loaded...") line sits at the top level of the module, so it
    runs the moment the module is imported. Python executes a module's code once on import.
    
# __name__ is a special variable. When you run a file directly, Python sets
 it to "__main__". When another file imports it, __name__ is the module's name ("product_utils").
 
# if __name__ == "__main__": is the guard you saw in PyCharm's sample main.py. 
 *** The code under it runs only when the file is executed directly, not when it's imported. It plays the role of
  Java's public static void main.
  
# Python searches for imports starting with the folder of the running script, which is
 why use_module.py finds product_utils.py next to it.  
"""