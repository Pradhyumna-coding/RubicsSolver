from rubics_solver.cube3x3 import Cube3x3,Cube3x3Validator, Cube3x3Move, Cube3x3Letter
from rubics_solver.visualizer.cube3x3 import Cube3x3TextVisualizer

cube = Cube3x3()
visualizer = Cube3x3TextVisualizer(cube)
visualizer.show()
visualizer.show_face(0)
visualizer.show_face(1)
visualizer.show_face(2)
visualizer.show_face(3)
visualizer.show_face(4)
visualizer.show_face(5)



moveU = Cube3x3Move(Cube3x3Letter.U)
moveD = Cube3x3Move(Cube3x3Letter.D)
moveL = Cube3x3Move(Cube3x3Letter.L)
moveR = Cube3x3Move(Cube3x3Letter.R)
moveF = Cube3x3Move(Cube3x3Letter.F)
moveB = Cube3x3Move(Cube3x3Letter.B)

# print("Applying U 4 times and showing state after each move")
# cube.apply_move(moveU)
# visualizer.show()
# cube.apply_move(moveU)
# visualizer.show()
# cube.apply_move(moveU)
# visualizer.show()
# cube.apply_move(moveU)
# visualizer.show()




