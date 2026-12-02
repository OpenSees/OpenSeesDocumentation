###########################################################
#                                                         #
# Procedure to compute ultimate lateral resistance, p_u,  #
#  and displacement at 50% of lateral capacity, y50, for  #
#  p-y springs representing cohesionless soil.            #
#                                                         #
#   Created by:   Hyung-suk Shin                          #
#                 University of Washington                #
#   Modified by:  Chris McGann                            #
#                 Pedro Arduino                           #
#                 Peter Mackenzie-Helnwein                #
#                 University of Washington                #
#                                                         #
#   Python version of get_pyParam.tcl                     #
#                                                         #
###########################################################

# references
#  American Petroleum Institute (API) (1987). Recommended Practice for Planning, Designing and
#   Constructing Fixed Offshore Platforms. API Recommended Practice 2A(RP-2A), Washington D.C,
#   17th edition.
#
#  Brinch Hansen, J. (1961). "The ultimate resistance of rigid piles against transversal forces."
#   Bulletin No. 12, Geoteknisk Institute, Copenhagen, 59.
#
#  Boulanger, R. W., Kutter, B. L., Brandenberg, S. J., Singh, P., and Chang, D. (2003). Pile
#   Foundations in liquefied and laterally spreading ground during earthquakes: Centrifuge experiments
#   and analyses. Center for Geotechnical Modeling, University of California at Davis, Davis, CA.
#   Rep. UCD/CGM-03/01.
#
#  Reese, L.C. and Van Impe, W.F. (2001), Single Piles and Pile Groups Under Lateral Loading.
#    A.A. Balkema, Rotterdam, Netherlands.

import math


def get_pyParam(pyDepth, gamma, phiDegree, b, pEleLength, puSwitch, kSwitch, gwtSwitch):
    """Return [pult, y50] for a PySimple1 p-y spring at depth pyDepth."""

    # ----------------------------------------------------------
    #  define ultimate lateral resistance, pult
    # ----------------------------------------------------------

    # pult is defined per API recommendations (Reese and Van Impe, 2001 or API, 1987) for puSwitch = 1
    #  OR per the method of Brinch Hansen (1961) for puSwitch = 2

    pi = 3.14159265358979
    phi = phiDegree * (pi / 180)
    zbRatio = pyDepth / b

    # -------API recommended method-------
    if puSwitch == 1:

        # obtain loading-type coefficient A for given depth-to-diameter ratio zb
        #  ---> values are obtained from a figure and are therefore approximate
        zb = [0.125 * i for i in range(41)]  # 0, 0.125, ..., 5.0
        As = [2.8460, 2.7105, 2.6242, 2.5257, 2.4271, 2.3409, 2.2546, 2.1437, 2.0575, 1.9589,
              1.8973, 1.8111, 1.7372, 1.6632, 1.5893, 1.5277, 1.4415, 1.3799, 1.3368, 1.2690,
              1.2074, 1.1581, 1.1211, 1.0780, 1.0349, 1.0164, 0.9979, 0.9733, 0.9610, 0.9487,
              0.9363, 0.9117, 0.8994, 0.8994, 0.8871, 0.8871, 0.8809, 0.8809, 0.8809, 0.8809,
              0.8809]

        # linear interpolation to define A for intermediate values of depth:diameter ratio
        for i in range(len(zb) - 1):
            if zb[i] <= zbRatio <= zb[i + 1]:
                A = (As[i + 1] - As[i]) / (zb[i + 1] - zb[i]) * (zbRatio - zb[i]) + As[i]
            elif zbRatio >= 5:
                A = 0.88

        # define common terms
        alpha = phi / 2
        beta = pi / 4 + phi / 2
        K0 = 0.4
        Ka = math.tan(pi / 4 - phi / 2) ** 2

        # terms for Equation (3.44), Reese and Van Impe (2001)
        c1 = K0 * math.tan(phi) * math.sin(beta) / (math.tan(beta - phi) * math.cos(alpha))
        c2 = math.tan(beta) / math.tan(beta - phi) * math.tan(beta) * math.tan(alpha)
        c3 = K0 * math.tan(beta) * (math.tan(phi) * math.sin(beta) - math.tan(alpha))
        c4 = math.tan(beta) / math.tan(beta - phi) - Ka

        # terms for Equation (3.45), Reese and Van Impe (2001)
        c5 = Ka * (math.tan(beta) ** 8 - 1)
        c6 = K0 * math.tan(phi) * math.tan(beta) ** 4

        # Equation (3.44), Reese and Van Impe (2001)
        pst = gamma * pyDepth * (pyDepth * (c1 + c2 + c3) + b * c4)

        # Equation (3.45), Reese and Van Impe (2001)
        psd = b * gamma * pyDepth * (c5 + c6)

        # pult is the lesser of pst and psd. At surface, an arbitrary value is defined
        if pst <= psd:
            pu = 0.01 if pyDepth == 0 else A * pst
        else:
            pu = A * psd

        # PySimple1 material formulated with pult as a force, not force/length, multiply by trib. length
        pult = pu * pEleLength

    # -------Brinch Hansen method-------
    elif puSwitch == 2:

        # pressure at ground surface
        Kqo = (math.exp((pi / 2 + phi) * math.tan(phi)) * math.cos(phi) * math.tan(pi / 4 + phi / 2)
               - math.exp(-(pi / 2 - phi) * math.tan(phi)) * math.cos(phi) * math.tan(pi / 4 - phi / 2))
        Kco = (1 / math.tan(phi)) * (math.exp((pi / 2 + phi) * math.tan(phi)) * math.cos(phi) * math.tan(pi / 4 + phi / 2) - 1)

        # pressure at great depth
        dcinf = 1.58 + 4.09 * math.tan(phi) ** 4
        Nc = (1 / math.tan(phi)) * math.exp(pi * math.tan(phi)) * (math.tan(pi / 4 + phi / 2) ** 2 - 1)
        Ko = 1 - math.sin(phi)
        Kcinf = Nc * dcinf
        Kqinf = Kcinf * Ko * math.tan(phi)

        # pressure at an arbitrary depth
        aq = (Kqo / (Kqinf - Kqo)) * (Ko * math.sin(phi) / math.sin(pi / 4 + phi / 2))
        KqD = (Kqo + Kqinf * aq * zbRatio) / (1 + aq * zbRatio)

        # ultimate lateral resistance
        pu = 0.01 if pyDepth == 0 else gamma * pyDepth * KqD * b

        # PySimple1 material formulated with pult as a force, not force/length, multiply by trib. length
        pult = pu * pEleLength

    # ----------------------------------------------------------
    #  define displacement at 50% lateral capacity, y50
    # ----------------------------------------------------------

    # values of y50 depend of the coefficent of subgrade reaction, k, which can be defined in several ways.
    #  for gwtSwitch = 1, k reflects soil above the groundwater table
    #  for gwtSwitch = 2, k reflects soil below the groundwater table
    #  a linear variation of k with depth is defined for kSwitch = 1 after API (1987)
    #  a parabolic variation of k with depth is defined for kSwitch = 2 after Boulanger et al. (2003)

    # API (1987) recommended subgrade modulus for given friction angle, values obtained from figure (approximate)
    ph = [28.8, 29.5, 30.0, 31.0, 32.0, 33.0, 34.0, 35.0, 36.0, 37.0, 38.0, 39.0, 40.0]

    # units of k are lb/in^3
    if gwtSwitch == 1:
        # subgrade modulus above the water table
        k = [10, 23, 45, 61, 80, 100, 120, 140, 160, 182, 215, 250, 275]
    else:
        # subgrade modulus below the water table
        k = [10, 20, 33, 42, 50, 60, 70, 85, 95, 107, 122, 141, 155]

    # linear interpolation for values of phi not represented above
    for i in range(len(ph) - 1):
        if ph[i] <= phiDegree <= ph[i + 1]:
            khat = (k[i + 1] - k[i]) / (ph[i + 1] - ph[i]) * (phiDegree - ph[i]) + k[i]

    # change units from (lb/in^3) to (kN/m^3)
    k_SIunits = khat * 271.45

    # define parabolic distribution of k with depth if desired (i.e. lin_par switch == 2)
    sigV = pyDepth * gamma
    if sigV == 0:
        sigV = 0.01

    if kSwitch == 2:
        # Equation (5-16), Boulanger et al. (2003)
        cSigma = (50 / sigV) ** 0.5
        # Equation (5-15), Boulanger et al. (2003)
        k_SIunits = cSigma * k_SIunits

    # define y50 based on pult and subgrade modulus k

    # based on API (1987) recommendations, p-y curves are described using tanh functions.
    # when half of full resistance has been mobilized, p(y50)/pult = 0.5
    atanh_value = math.atanh(0.5)

    # need to be careful at ground surface (don't want to divide by zero)
    if pyDepth == 0.0:
        pyDepth = 0.01

    # compute y50 (need to use pult in units of force/length, and also divide out the coeff. A)
    y50 = 0.5 * (pu / A) / (k_SIunits * pyDepth) * atanh_value

    # return pult and y50 parameters
    return [pult, y50]
