# see https://docs.python.org/3/library/pkgutil.html
# from pkgutil import extend_path
# __path__ = extend_path(__path__, __name__)

# switched to setuptools solution based on pkg_resources
__path__ = __import__("pkgutil").extend_path(__path__, __name__)
