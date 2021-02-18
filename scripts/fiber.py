import fastpli.model.sandbox
import fastpli.model.solver
import fastpli.simulation
import fastpli.analysis
import fastpli.tools
import fastpli.io

import time
import matplotlib.pyplot as plt
import multiprocessing as mp
import numpy as np
import scipy.interpolate as si

pool = mp.Pool(2)
np.random.seed(42)

# two crossing main bundle

fr = 10
t = np.linspace(0, 2 * np.pi, 42)
fb = np.array([t * 50, 20 * np.sin(t), 0 * t]).T

# interpolate left and right bundle for smoother
population = fastpli.model.sandbox.seeds.triangular_circle(5 * fr, 1 * fr)
fiber_radii = np.random.uniform(0.5 * fr, 2 * fr, population.shape[0])
ffb = fastpli.model.sandbox.build.bundle(fb, population, fiber_radii)

# Solving
solver = fastpli.model.solver.Solver()
solver.fiber_bundles = ffb
solver.obj_min_radius = 2 * fr
solver.obj_mean_length = 2 * fr
solver.omp_num_threads = 2

solver.apply_boundary_conditions()
ffb = ffb.cut(([0, -150, -150], [300, 150, 150]))

fbs = solver.fiber_bundles
for fb in fbs:
    for f in fb:
        f.points += np.random.uniform(-1, 1, f.points.shape)
solver.fiber_bundles = fbs

for i in range(1000):
    solved = solver.step()
    if i % 10 == 0:
        solver.draw_scene()
        solver.fiber_bundles = solver.fiber_bundles.cut(
            ([0, -150, -150], [300, 150, 150]))
    if solved:
        break
solver.draw_scene()
# time.sleep(4.2)
solver.close_scene()

fbb = solver.fiber_bundles
ffb = ffb.rotate(fastpli.tools.rotation.y(np.deg2rad(1)), [25 * t[-1], 0, 0])

# Simulation: generate discretised volume
simpli = fastpli.simulation.Simpli()
simpli.omp_num_threads = 2
simpli.voxel_size = 0.2  # in micro meter
simpli.set_voi([50, -100, -10], [250, 100, 10])  # in micro meter
simpli.fiber_bundles = fbb
simpli.fiber_bundles.layers = [[(0.4, 0, 5, 'b'), (0.6, -0.001, 5, 'p'),
                                (0.8, -0.001, 5, 'p'), (1.0, -0.001, 5, 'p')]
                              ] * len(simpli.fiber_bundles)
print('Memory:', str(round(simpli.memory_usage('MB'), 2)) + ' MB')

tissue, optical_axis, tissue_properties = simpli.generate_tissue()

fig, axs = plt.subplots(1, 2, figsize=(5, 2.5))
axs[0].imshow(np.mean(np.swapaxes(tissue, 0, 1), -1))
axs[0].axis("off")
axs[1].imshow(tissue[:, :, tissue.shape[-1] // 2].T)
axs[1].axis("off")
fig.tight_layout()
plt.savefig("images/fiber_layer_tissue.png")
# plt.show()

# # Simulation: measurment
# simpli.filter_rotations = np.deg2rad([0, 30, 60, 90, 120, 150])
# simpli.light_intensity = 26000  # a.u.
# simpli.wavelength = 525  # in nm
# simpli.pixel_size = 20  # in micro meter
# simpli.optical_sigma = 0.71  # in pixel size
# simpli.noise_model = lambda x: np.random.negative_binomial(x / (3 - 1), 1 / 3)
# simpli.tilts = np.deg2rad([(0, 0), (5.5, 0), (5.5, 90), (5.5, 180), (5.5, 270)])

# tilting_stack = []
# for theta, phi in simpli.tilts:
#     print(f'Tilt: theta={np.rad2deg(theta):.1f}, phi={np.rad2deg(phi):.1f}')
#     images = simpli.run_simulation(tissue, optical_axis, tissue_properties,
#                                    theta, phi)

#     _, images = simpli.apply_optic(images)
#     tilting_stack.append(images)

# print('Generating modalities')
# transmittance, direction, retardation = simpli.apply_epa(tilting_stack[0])

# print('Tiltin analysis')
# rofl_direction, rofl_incl, rofl_t_rel, _ = simpli.apply_rofl(tilting_stack,
#                                                              mp_pool=pool)
# fom = fastpli.analysis.images.fom_hsv_black(rofl_direction, rofl_incl)

# # plot results
# fig, axs = plt.subplots(1, 3, sharey=True, figsize=(15, 5))
# axs[0].imshow(transmittance.T, origin='lower', interpolation='nearest')
# axs[0].set_title('transmittance')
# axs[1].imshow(direction.T, origin='lower', interpolation='nearest')
# axs[1].set_title('direction')
# axs[2].imshow(retardation.T, origin='lower', interpolation='nearest')
# axs[2].set_title('retardation')

# fig, axs = plt.subplots(1, 4, sharey=True, figsize=(20, 5))
# axs[0].imshow(rofl_direction.T, origin='lower', interpolation='nearest')
# axs[0].set_title('direction')
# axs[1].imshow(rofl_incl.T, origin='lower', interpolation='nearest')
# axs[1].set_title('inclination')
# axs[2].imshow(rofl_t_rel.T, origin='lower', interpolation='nearest')
# axs[2].set_title('t_rel')
# axs[3].imshow(np.swapaxes(fom, 0, 1), origin='lower', interpolation='nearest')
# axs[3].set_title('fom')

# fig, axs = plt.subplots(1, 1, figsize=(1, 1))
# plt.imshow(np.swapaxes(fastpli.analysis.images.hsv_black_sphere(), 0, 1))
# plt.title('fom - legend')
# plt.axis('off')
# plt.show()
