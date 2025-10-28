import numpy as np

r"""Ideal rocket propulsion relations for c* and C_F.

This module uses the ideal assumptions for isentropic and choked flow in order to calculate rocket performance.

The following equations are implemented:
- Characteristic velocity \(c^*\)
- Thrust coefficient \(C_F\)

.. math::
\( c^* = \sqrt{\frac{1}{\gamma} \left(\frac{\gamma + 1}{2}\right)
        ^{\frac{\gamma + 1}{\gamma - 1}} R T_0} \)
    
\( C_F = \sqrt{\frac{2 \gamma^2}{\gamma - 1} \left(\frac{2}{\gamma + 1}
        \right)^{\frac{\gamma + 1}{\gamma - 1}} \left(1 - \left(\frac{p_e}{p_0}\right)^{\frac{\gamma - 1}{\gamma}}\right)} + \left(\frac{p_e - p_0}{p_0}\right) \frac{A_e}{A^*} \)  

The following assumptions are made:
- Ideal gas behavior, isentropic flow, choked flow at throat
- Inputs are all within acceptable physical ranges
"""

__all__ = ["c_star", "c_f"]


def c_star(gamma, R, T0):
    r"""Calculate the characteristic velocity \(c^*\) for an ideal gas in a choked nozzle.
    
    .. math::
    \( c^* = \sqrt{\frac{1}{\gamma} \left(\frac{\gamma + 1}{2}\right)
        ^{\frac{\gamma + 1}{\gamma - 1}} R T_0} \)
    
    
    Parameters
    ==========
    gamma: float or array
    - Specific heat ratio of the gas (> 1).
    R: float or array 
    - Specific gas constant [J/kg-K] (> 0).
    T0: float or array
    - Stagnation temperature [K] (> 0).
    
    Outputs
    =======
    A float or np.ndarray
    - Characteristic velocity \(c^*\) [m/s].
    
    Checks
    =======
    TypeError
    - If inputs are not float or np.ndarray.
    ValueError
    - If domain constraints are violated. 
    """

    if any(isinstance(var, (str, bytes)) for var in (gamma, R, T0)):
        raise TypeError("gamma, R, and T0 must be numeric inputs")
    
    gamma = np.asarray(gamma, dtype = float)
    R = np.asarray(R, dtype = float)
    T0 = np.asarray(T0, dtype = float)
    
    if gamma.size == 0 or R.size == 0 or T0.size == 0:
        raise ValueError("gamma, R, and T0 cannot be empty")
    if np.any(gamma <= 1):
        raise ValueError("gamma must be > 1")
    if np.any(R <= 0.0) or np.any(T0 <= 0.0):
        raise ValueError("R and T0 must be > 0")
    
    Vc = np.sqrt(1/gamma * ((gamma + 1)/2)**((gamma + 1)/(gamma - 1)) * R * T0)
    return Vc

def c_f(gamma, pepo, papo, AeAstar):
    r"""Calculate the thrust coefficient \(C_F\) of a rocket nozzle under ideal conditions (isentropic flow).
     
    .. math::
    \( C_F = \sqrt{\frac{2 \gamma^2}{\gamma - 1} \left(\frac{2}{\gamma + 1}
        \right)^{\frac{\gamma + 1}{\gamma - 1}} \left(1 - \left(\frac{p_e}{p_0}\right)^{\frac{\gamma - 1}{\gamma}}\right)} + \left(\frac{p_e - p_0}{p_0}\right) \frac{A_e}{A^*} \)  

    Parameters
    ==========
    gamma: float or array
    - Specific heat ratio of the gas (> 1).
    pepo: float or array 
    - Pressure ratio for exit and stagnation pressures \(p_e/p_0\).
    papo: float or array
    - Pressure ratio for ambient and stagnation pressures \(p_a/p_0\).
    AeAstar: float or array
    - Area ratio for exit and throat areas \(A_e/A^*\) (>= 1).

    Outputs
    =======
    A float or np.ndarray
    - Thrust coefficient \(C_F\) (dimensionless).

    Checks
    =======
    TypeError
    - If inputs are not float or np.ndarray.
    ValueError
    - If domain constraints are violated.
    """

    if any(isinstance(var, (str, bytes)) for var in (gamma, pepo, papo, AeAstar)):
        raise TypeError("Gamma, pepo, papo, and AeAstar must be numeric inputs")    
  
    gamma = np.asarray(gamma, dtype = float)
    pepo = np.asarray(pepo, dtype = float)
    papo = np.asarray(papo, dtype = float)
    AeAstar = np.asarray(AeAstar, dtype = float)

    if any(a.size == 0 for a in (gamma, pepo, papo, AeAstar)):
        raise ValueError("Gamma, pepo, papo, and AeAstar cannot be empty")
    if np.any(gamma <= 1):
        raise ValueError("Gamma must be > 1")
    if np.any((pepo < 0) | (pepo > 1)):
        raise ValueError("pe/p0 must be in [0,1]")
    if np.any((papo < 0) | (papo > 1)):
        raise ValueError("pa/p0 must be in [0,1]")    
    if np.any(AeAstar < 1):
        raise ValueError("Ae/A* must be >= 1")
    
    CF1 = ((2*(gamma**2)/(gamma - 1))*(2/(gamma + 1))**((gamma + 1)/(gamma - 1))*(1-(pepo)**((gamma - 1)/gamma)))
    CF2 = np.sqrt(CF1)

    return CF2 + (pepo - papo) * AeAstar 