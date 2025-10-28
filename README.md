
# rocket_relations
 Short description: This is a small Python packages for **ideal rocket relations** including: 
    - Characteristic velocity 'c*'
    - Thrust Coefficient 'C_F'
For isentropic, choked flow. 

 ## Installation
 Download the source code or clone the repo locally.
 In the project root directory, open a terminal and create/activate a fresh conda environment (or reuse an existing one):
 ```
 bash
 conda create-n rocketenv python=3.14
 conda activate rocketenv
 pip install -e .
 ```
 ## Quickstart
```
python

 from rocket relations import c_star, c_f

 gamma = 1.2
 R = 350
 T0 = 3500
 pepo = 0.0125
 papo = 0.02
 AeAstar = 10

 cstar = c_star(gamma, R, T0)
 cF = c_f(gamma, pepo, papo, AeAstar)

 print("c* =", cstar)
 print("C_F =", cF)
 ```

## Find Details
To find help regarding the rocket_relations package, input the following into your python environment:
```
python

 import rocket_relations as rr
 help(rr.c_star)
 help(rr.c_f)
 ```

## Running the Tests
To run the test, type the following:
```
bash

 pip install pytest
 pytest -q
```
Passing for this project requires the following output: **13 passed**


