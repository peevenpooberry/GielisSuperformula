# Gielis Superformula
Made by Steven Engelbretson,
Last updated: 2/23/26

### How to Run Program
1. Create Conda environment with the `environment.yml` file in directory.
```
conda env create -f environment.yml
conda activate Superformula
```
2. Use conda environment as interpreter in VS Code or python IDE as chosen
3. Run file in the IDE and an interactive matplotlib window should appear.

### Current Issues
+ Python is a slow language, but runnning a simulation especially in 3D graphics in Matplotlib is even slower.
+ Ocassionally there can be problems when manipulating the graph and quickly changing the parameters or mode, but this is mostly a matplotlib problem, however there can be much more safety coding implemented.
+ If I wanted to keep this in Python I might try using the pygame library as it is better for real-time simulations, or I could use a compiled language like C++ with OpenGL, but that would take a lot of work to implement the screen and textures :( (but it could be fun idk)