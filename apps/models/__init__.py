from apps.models.user import User  # Import your user model here

__all__ = ["User"] 
# what is that: This line defines the __all__ variable, which is a list of public objects of that module. It specifies that when you import * from this module, only the User class will be imported. This is a way to control what is exposed when using wildcard imports.