size = (4,3)
class constants:
    rotationMatrix = [(0, x) for x in range(size[1])] + [(x, size[1]-1) for x in range(size[0])][1:] + [(size[0]-1, x) for x in range(size[1]-1,0,-1)][1:] + [(x, 0) for x in range(size[0]-1,0,-1)]
    
    turn = {"up":"swap [f(f),l(*)],[f(u),l(*)],[f(b),l(*)],[f(d),l(*)] :: rot [f(l),t(-1)] :: rot [f(r),t(1)]"}