import numpy as np
for L in (8, 31, 128, 256):
    d = np.arange(L)[:, None] - np.arange(L)
    p = np.linalg.eigvalsh(.5*np.sinc(.5*d))
    assert np.allclose(p + p[::-1], 1)
    z = p[np.argsort(abs(p-.5))[:3]]
    a = (np.sqrt(z)+np.sqrt(1-z))/np.sqrt(2)
    assert np.allclose(a*a, .5+np.sqrt(z*(1-z)))
    print(L, np.cumprod(a*a))
print('OK')
