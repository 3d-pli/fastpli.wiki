# convert -delay 5 -loop 0 *.ppm solver_0.gif
# gifsicle --colors 256 --crop 150,145+500x500 --output solver_1_cropped.gif solver_1.gif
# gifsicle --colors 256 --crop 134,106+500x500 --output solver_0_cropped.gif solver_0.gif

#%%
import fastpli.model.solver
import fastpli.model.sandbox
import fastpli.io
import numpy as np

phi = np.linspace(0, 1 / 2 * np.pi, 16)
fiber_bundle_trj = 200 * np.array([np.cos(phi), np.sin(phi), 0 * phi]).T
population = fastpli.model.sandbox.seeds.triangular_circle(20, 5)
fiber_radii = np.random.uniform(2.0, 10.0, population.shape[0])
fiber_bundle = fastpli.model.sandbox.build.bundle(fiber_bundle_trj, population,
                                                  fiber_radii)

solver = fastpli.model.solver.Solver()
solver.fiber_bundles = [fiber_bundle]

# run solver
for i in range(1000):
    solved = solver.step()
    solver.draw_scene()

    if i % 5 == 0:
        solver.save_ppm(f'solver_0_{i:03}.ppm')

    if solved:
        break

solver.close_scene()

fastpli.io.fiber_bundles.save('result_0.dat',
                              solver.fiber_bundles)

#%%
import fastpli.model.solver
import fastpli.model.sandbox
import fastpli.io
import numpy as np

fiber_bundle_trj_0 = [[-150, 0, 0], [150, 0, 0]]
fiber_bundle_trj_1 = [[0, -150, 0], [0, 150, 0]]

population = fastpli.model.sandbox.seeds.triangular_circle(20, 5)

fiber_radii = np.random.uniform(2.0, 10.0, population.shape[0])
fiber_bundle_0 = fastpli.model.sandbox.build.bundle(fiber_bundle_trj_0,
                                                    population, fiber_radii)

fiber_radii = np.random.uniform(2.0, 10.0, population.shape[0])
fiber_bundle_1 = fastpli.model.sandbox.build.bundle(fiber_bundle_trj_1,
                                                    population, fiber_radii)

solver = fastpli.model.solver.Solver()
solver.omp_num_threads = 2
solver.fiber_bundles = [fiber_bundle_0, fiber_bundle_1]
solver.obj_min_radius = 10
solver.obj_mean_length = 30

# run solver
for i in range(1000):
    solved = solver.step()
    if i % 5 == 0:
        solver.draw_scene()
        solver.save_ppm(f'solver_1_{i:03}.ppm')
    if solved:
        break

solver.close_scene()

fastpli.io.fiber_bundles.save('result_1.dat',
                              solver.fiber_bundles)

#%%
import fastpli.model.solver
import fastpli.model.sandbox
import fastpli.io
import numpy as np
# run solver
solver.fiber_bundles = fiber_bundles
solver.obj_min_radius = 10
solver.obj_mean_length = 30
solver.apply_boundary_conditions(n_max=10)
print(fiber_bundles[0][0].shape)
print(solver.fiber_bundles[0][0].shape)

solver.save_ppm(f'solver_2_0.ppm')

fbs = solver.fiber_bundles
for i, fb in enumerate(fbs):
    for j, _ in enumerate(fb):
        fbs[i][j][:,:3] += np.random.uniform(-10,10,(fbs[i][j].shape[0],3))
        fbs[i][j][:,3] *= np.random.uniform(0.5,2,(fbs[i][j].shape[0]))

N = 1000
solver.fiber_bundles = fbs
solver.save_ppm(f'solver_2_1.ppm')
for i in range(N):
    solved = solver.step()
    if i % 5 == 0:
        solver.draw_scene()
        solver.save_ppm(f'solver_1_{i:03}.ppm')
    if solved:
        break

solver.save_ppm(f'solver_2_1.ppm')

# plot_fiber_bundles(solver.fiber_bundles, ['b', 'r'])
# plt.show()
