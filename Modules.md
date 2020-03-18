# Module `fastpli` <a name="fastpli"></a>

## Sub-modules
* [fastpli.analysis](#fastpli.analysis)
* [fastpli.io](#fastpli.io)
* [fastpli.model](#fastpli.model)
* [fastpli.objects](#fastpli.objects)
* [fastpli.simulation](#fastpli.simulation)
* [fastpli.tools](#fastpli.tools)
* [fastpli.version](#fastpli.version)

# Module `fastpli.analysis` <a name="fastpli.analysis"></a>

## Sub-modules
* [fastpli.analysis.affine_transformation](#fastpli.analysis.affine_transformation)
* [fastpli.analysis.epa](#fastpli.analysis.epa)
* [fastpli.analysis.images](#fastpli.analysis.images)
* [fastpli.analysis.orientation](#fastpli.analysis.orientation)
* [fastpli.analysis.rofl](#fastpli.analysis.rofl)



# Module `fastpli.analysis.affine_transformation` <a name="fastpli.analysis.affine_transformation"></a>
Methods for calculating and applying affine transformation to coordinates and images.



## Functions

### Function `calc_matrix` <a name="fastpli.analysis.affine_transformation.calc_matrix"></a>


`def calc_matrix(p_in, p_out)`

Calculate the affine transformation matrix.
##### Parameters
**`p_in`**, **`p_out`** :&ensp;(`3`,`2`)-`array_like`
: list of 3 x 2d points which will be transformed from p_in to p_out
##### Returns
**`res`** :&ensp;(`3x3`)-`array`
: affine transformation matrix


### Function `exec_matrix` <a name="fastpli.analysis.affine_transformation.exec_matrix"></a>


`def exec_matrix(M, x, y)`

Execute the affine transformation.
##### Parameters
**`M`** :&ensp;(`3`,`3`)-`array`
: affine transformation matrix

**`x`**, **`y`** :&ensp;`float`
: 2d coordinates to transform
##### Returns
**`res`** :&ensp;`float`, `float`
: transformed coordinates


### Function `image` <a name="fastpli.analysis.affine_transformation.image"></a>


`def image(image, M, mode='nearest')`

Execute the affine transformation on simpli images[x,y,rho].
##### Parameters
**[`image()`](#fastpli.analysis.affine_transformation.image)** :&ensp;`2d`-`array`
: image to transform

**`M`** :&ensp;`float`
: affine transformation matrix

**`mode`** :&ensp;`str`
: "nearest", "linear", "cubic" interpolation mode
##### Returns
**`res`** :&ensp;`2d`-`array`
: transformed image



# Module `fastpli.analysis.epa` <a name="fastpli.analysis.epa"></a>
Analyse Methods for PLI signals



## Functions

### Function `direction` <a name="fastpli.analysis.epa.direction"></a>


`def direction(data)`

Calculates direction map for a PLI image sequence
##### Parameters
**`data`** :&ensp;`array_like`
: (x,y,rho)-array, rho index must be equidistance between [0,180) degree
##### Returns
**`res`** :&ensp;[`direction()`](#fastpli.analysis.epa.direction)
: &nbsp;


### Function `epa` <a name="fastpli.analysis.epa.epa"></a>


`def epa(data)`

Calculates modalities for a PLI image sequence
##### Parameters
**`data`** :&ensp;(`x`,`y`,`rho`)-`array_like`
: rho index must be equidistance between [0,180) degree
##### Returns
**`res`** :&ensp;`transmittance`, [`direction()`](#fastpli.analysis.epa.direction), `retardation`
: &nbsp;



# Module `fastpli.analysis.images` <a name="fastpli.analysis.images"></a>
Methods for Fiber Orientation Maps and vectors



## Functions

### Function `fom_hsv_black` <a name="fastpli.analysis.images.fom_hsv_black"></a>


`def fom_hsv_black(direction, inclination, mask=None)`

Calculates the fiber orientation map in hsv_black from direction and inclination
##### Parameters
**`direction`** :&ensp;`2d`-`array`
: direction in radian

**`inclination`** :&ensp;`2d`-`array`
: inclination in radian

**`mask`** :&ensp;`2d`-`array`(`bool`), optional
: mask
##### Returns
**`res`** :&ensp;`rgb`-`array`
: resulting hsv-black fom


### Function `fom_rgb` <a name="fastpli.analysis.images.fom_rgb"></a>


`def fom_rgb(direction, inclination, mask=None)`

Calculates the fiber orientation map in hsv_black from direction and inclination
##### Parameters
**`direction`** :&ensp;`2d`-`array`
: direction in radian

**`inclination`** :&ensp;`2d`-`array`
: inclination in radian

**`mask`** :&ensp;`2d`-`array`(`bool`), optional
: mask
##### Returns
**`res`** :&ensp;`rgb`-`array`
: resulting hsv-black fom


### Function `hsv_black_sphere` <a name="fastpli.analysis.images.hsv_black_sphere"></a>


`def hsv_black_sphere(n=128)`

Creates a hsv_black color sphere legend.
##### Parameters
**`n`** :&ensp;`int`
: length and height of resulting image
##### Returns
**`res`** :&ensp;`rgb`-`array`
: resulting sphere


### Function `rgb_sphere` <a name="fastpli.analysis.images.rgb_sphere"></a>


`def rgb_sphere(n=128)`

Creates a rgb color sphere legend.
##### Parameters
**`n`** :&ensp;`int`
: length and height of resulting image
##### Returns
**`res`** :&ensp;`rgb`-`array`
: resulting sphere


### Function `unit_vectors` <a name="fastpli.analysis.images.unit_vectors"></a>


`def unit_vectors(direction, inclination, mask=None)`

Calculates the unit vector from direction and inclination
##### Parameters
**`direction`** :&ensp;`2d`-`array`
: direction in radian

**`inclination`** :&ensp;`2d`-`array`
: inclination in radian

**`mask`** :&ensp;`2d`-`array`(`bool`), optional
: mask
##### Returns
**`res`** :&ensp;`2d`-`array`, `2d`-`array`, `2d`-`array`
: x-, y- and z-vector component in arrays



# Module `fastpli.analysis.orientation` <a name="fastpli.analysis.orientation"></a>
Analyse Methods fiber_bundles orientations



## Functions

### Function `fiber_statistic` <a name="fastpli.analysis.orientation.fiber_statistic"></a>


`def fiber_statistic(fiber_bundles, plot='scatter', rticks=[10, 20, 30, 40, 50, 60, 70, 80, 90])`

Calculates the orientation of all fiber segments and plots the result.
##### Parameters
**`fiber_bundles`** :&ensp;[[(`nx4`)-`array`]]
: fiber_bundle object

**`plot`** :&ensp;`str` 
: "scatter" or "histogram" plot

**`rticks`** :&ensp;`list`
: list of radial ticks
##### Returns
**`res`** :&ensp;`1d`-`array`, `1d`-`array`
: arrays of spherical coordinates phi and theta for all fiber segments



# Module `fastpli.analysis.rofl` <a name="fastpli.analysis.rofl"></a>
Analyse Methods for tilted PLI signals with ROFL algorithm
<https://doi.org/10.3389/fnana.2018.00075>



## Functions

### Function `rofl` <a name="fastpli.analysis.rofl.rofl"></a>


`def rofl(data, tilt_angle=0.09599310885968812, gain=3, dir_offset=0, grad_mode=False)`

Calculates modalities for a PLI image sequence
##### Parameters
**`data`** :&ensp;(`tilts`, `rho`)-`array_like`
: tilts must be [(0,0), (tilt_angle,0), (tilt_angle,pi/2), (tilt_angle,pi), (tilt_angle,3/2*pi)]
rho must be equidistance between [0,pi)
##### Returns
res : direction, inclination, trel, ...



# Module `fastpli.io` <a name="fastpli.io"></a>



## Sub-modules
* [fastpli.io.fiber_bundles](#fastpli.io.fiber_bundles)
* [fastpli.io.label_converter](#fastpli.io.label_converter)



# Module `fastpli.io.fiber_bundles` <a name="fastpli.io.fiber_bundles"></a>
Methods for loading and saving fiber_bundles objects into .dat and .h5 files



## Functions

### Function `load` <a name="fastpli.io.fiber_bundles.load"></a>


`def load(file_name, group_name='/')`

Load fiberbundles configurations from a text file oder hdf5 file
##### Parameters
**`file_name`** :&ensp;`string`
: path to file

**`group_name`** :&ensp;`string`, optional
: path inside hdf5-file for fiber bundles
##### Returns
**`res`** :&ensp;`list`(`list`(`fiber`)), `fibers` `are` (`n`,`4`)-`arrays` `with` (`x`,`y`,`z`,`radii`) `for` `each` `fiber` `point`
: &nbsp;


### Function `load_dat` <a name="fastpli.io.fiber_bundles.load_dat"></a>


`def load_dat(file)`

Load fiberbundles configurations from a text file oder hdf5 file
##### Parameters
**`file`** :&ensp;`file` `object`
: opened file: with open(file_name, 'r') as file:
##### Returns
**`res`** :&ensp;`list`(`list`(`fiber`)), `fibers` `are` (`n`,`4`)-`arrays` `with` (`x`,`y`,`z`,`radii`) `for` `each` `fiber` `point`
: &nbsp;


### Function `load_h5` <a name="fastpli.io.fiber_bundles.load_h5"></a>


`def load_h5(h5f)`

Load fiberbundles configurations from a hdf5 class
##### Parameters
**`h5f`** :&ensp;`hdf5` `class`
: h5-file or group object
##### Returns
**`res`** :&ensp;`list`(`list`(`fiber`)), `fibers` `are` (`n`,`4`)-`arrays` `with` (`x`,`y`,`z`,`radii`) `for` `each` `fiber` `point`
: &nbsp;


### Function `save` <a name="fastpli.io.fiber_bundles.save"></a>


`def save(file_name, fiber_bundles, group_name='/', mode='w-')`

Save fiberbundles configurations to a text file oder hdf5 file
##### Parameters
**`file_name`** :&ensp;`string`
: path to file

**`fiber_bundles`** :&ensp;`list`( `list`( (`n`,`4`)-`array_like` ) )
: &nbsp;

**`group_name`** :&ensp;`string`, optional
: path inside hdf5-file for fiber bundles

**`mode`** :&ensp;`string`, optional
: file mode of open() or h5py.File()


### Function `save_dat` <a name="fastpli.io.fiber_bundles.save_dat"></a>


`def save_dat(file, fiber_bundles)`

Save fiberbundles configurations to a text file oder hdf5 file
##### Parameters
**`file_obj`** :&ensp;`file` `object`
: opened file: with open(file_name, 'w-') as file:

**`fiber_bundles`** :&ensp;`list`( `list`( (`n`,`4`)-`array_like` ) )
: &nbsp;


### Function `save_h5` <a name="fastpli.io.fiber_bundles.save_h5"></a>


`def save_h5(h5f, fiber_bundles)`

Save fiberbundles configurations inside a hdf5 file
##### Parameters
**`h5f`** :&ensp;`hdf5` `class`
: h5-file or group object

**`fiber_bundles`** :&ensp;`list`( `list`( (`n`,`4`)-`array_like` ) )
: &nbsp;



# Module `fastpli.io.label_converter` <a name="fastpli.io.label_converter"></a>
Methods for converting the simpli label_field into different formats.



## Functions

### Function `h5_to_binary` <a name="fastpli.io.label_converter.h5_to_binary"></a>


`def h5_to_binary(file_in, dset_name, file_out, gray_level, replace=[])`

Converts label_field inside h5 file into a binary file
##### Parameters
**`file_in`** :&ensp;`str`
: path to h5-file

**`dset_name`** :&ensp;`str`
: label_field path in h5 file

**`file_out`** :&ensp;`str`
: output name

**`gray_level`** :&ensp;`int`
: number of gray values for header

**`replace`** :&ensp;[(`a`,`b`), `...`], optional
: list of replacing value a with value b


### Function `h5_to_txt` <a name="fastpli.io.label_converter.h5_to_txt"></a>


`def h5_to_txt(file_in, dset_name, file_out, gray_level, replace=[])`

Converts label_field inside h5 file into a txt file
##### Parameters
**`file_in`** :&ensp;`str`
: path to h5-file

**`dset_name`** :&ensp;`str`
: label_field path in h5 file

**`file_out`** :&ensp;`str`
: output name

**`gray_level`** :&ensp;`int`
: number of gray values for header

**`replace`** :&ensp;[(`a`,`b`), `...`], optional
: list of replacing value a with value b


### Function `label_to_binary` <a name="fastpli.io.label_converter.label_to_binary"></a>


`def label_to_binary(data, file_name, gray_level, replace=[])`

Converts the label_field into a binary file
##### Parameters
**`data`** :&ensp;(`x`,`y`,`z`)-`array`
: label_field from simpli

**`file_name`** :&ensp;`str`
: path for binary file

**`gray_level`** :&ensp;`int`
: number of gray values for header

**`replace`** :&ensp;[(`a`,`b`), `...`], optional
: list of replacing value a with value b


### Function `label_to_txt` <a name="fastpli.io.label_converter.label_to_txt"></a>


`def label_to_txt(data, file_name, gray_level, replace=[])`

Converts the label_field into a txt file
##### Parameters
**`data`** :&ensp;(`x`,`y`,`z`)-`array`
: label_field from simpli

**`file_name`** :&ensp;`str`
: path for txt file

**`gray_level`** :&ensp;`int`
: number of gray values for header

**`replace`** :&ensp;[(`a`,`b`), `...`], optional
: list of replacing value a with value b


### Function `tqdm` <a name="fastpli.io.label_converter.tqdm"></a>


`def tqdm(x)`




# Module `fastpli.model` <a name="fastpli.model"></a>



## Sub-modules
* [fastpli.model.sandbox](#fastpli.model.sandbox)
* [fastpli.model.solver](#fastpli.model.solver)



# Module `fastpli.model.sandbox` <a name="fastpli.model.sandbox"></a>



## Sub-modules
* [fastpli.model.sandbox.build](#fastpli.model.sandbox.build)
* [fastpli.model.sandbox.seeds](#fastpli.model.sandbox.seeds)



# Module `fastpli.model.sandbox.build` <a name="fastpli.model.sandbox.build"></a>
Methods for building fiber_bundles
optimized with numba



## Functions

### Function `add_radii` <a name="fastpli.model.sandbox.build.add_radii"></a>


`def add_radii(fiber_bundle, radii)`

Adding radii to a fiber_bundle
##### Parameters
**`fiber_bundle`** :&ensp;[(,`3`)-`array_like`]
: (x,y,z)-points of fibers

**`radii`** :&ensp;(`n`,)-`array_like`
: individual radii for each fiber inside the fiber_bundle
##### Returns
**`res`** :&ensp;`list`((`nx4`)-`array`)
: list of fibers with (x,y,z,r)-coordinates


### Function `bundle` <a name="fastpli.model.sandbox.build.bundle"></a>


`def bundle(traj, seeds, radii, scale=1)`

Generates a fiber bundle along a trajectory. The fibers will be generated coresponding to their seed points. They can be scaled along the trajectory.
##### Parameters
**`traj`** :&ensp;(`n`,`3`)-`array_like`
: fiber_bundle trajectory

**`seeds`** :&ensp;(`m`,`2`)-`array_like`
: fiber seed points on a 2d plane

**`radii`** :&ensp;`float` or (`m`,)-`array_like`
: fiber seeds constant or individual radii

**`scale`** :&ensp;(`n`,)-`array_like`, optional
: scale seeds along traj
##### Returns
**`res`** :&ensp;`list`((`nx4`)-`array`)
: list of fibers with (x,y,z,r)-coordinates


### Function `cuboid` <a name="fastpli.model.sandbox.build.cuboid"></a>


`def cuboid(p, q, phi, theta, seeds, radii)`

Generated a fiber bundle inside a cuboid along a axis
##### Parameters
p,q : (3,)-array_like
(x,y,z)-points of cuboid corners
**`phi`**, **`theta`** :&ensp;`float`
: spherical angles of axis

**`seeds`** :&ensp;(`m`,`2`)-`array_like`
: fiber seeds on a 2d plane

**`radii`** :&ensp;`float` or (`n`,)-`array_like`
: fiber seeds radii
##### Returns
**`res`** :&ensp;`list`((`nx4`)-`array`)
: list of fibers with (x,y,z,r)-coordinates


### Function `cylinder` <a name="fastpli.model.sandbox.build.cylinder"></a>


`def cylinder(p, q, r_in, r_out, seeds, radii=1, alpha=0, beta=6.283185307179586, mode='p', steps=360)`

Generated a fiber bundle inside a cylinder
##### Parameters
p,q : (3,)-array_like
(x,y,z)-points of begin and end of cylinder
r_in,r_out : 
inner and outer radius of cylinder
**`seeds`** :&ensp;(`m`,`2`)-`array_like`
: fiber seeds on a 2d plane

**`radii`** :&ensp;`float` or (`n`,)-`array_like`
: fiber seeds radii

**`alpha`**, **`beta`** :&ensp;`float`
: fibers are between alpha end beta inside cylinder

**`mode`** :&ensp;`char` or `string`
: "p", "parallel", "c", "circular", "r", "radial"

**`steps`** :&ensp;`int`
: steps along fibers in circular mode
##### Returns
**`res`** :&ensp;`list`((`nx4`)-`array`)
: list of fibers with (x,y,z,r)-coordinates



# Module `fastpli.model.sandbox.seeds` <a name="fastpli.model.sandbox.seeds"></a>




## Functions

### Function `crop_circle` <a name="fastpli.model.sandbox.seeds.crop_circle"></a>


`def crop_circle(radius, seeds, center=[0, 0], radii=0)`

Crops a sequence of 2-dim points inside a circle.
##### Parameters
**`radius`** :&ensp;`float`
: radius of circle area

**`seeds`** :&ensp;(`n`,`2`)-`array_like`
: to be cropped seed points

**`center`** :&ensp;(`2`,)-`array_like`
: center of circle

**`radii`** :&ensp;`float` or (`n`,)-`array_like`, optional
: seed points will be iterpreted as cricles with a global or individual radii
##### Returns
**`res`** :&ensp;(`nx2`)-`array`
: cropped seed points


### Function `crop_rectangle` <a name="fastpli.model.sandbox.seeds.crop_rectangle"></a>


`def crop_rectangle(a, b, seeds, radii=0)`

Crops a sequence of 2-dim points inside a rectangle.
##### Parameters
**`a`**, **`b`** :&ensp;`float`
: cropping between [0,a]x[0,b]

**`a`**, **`b`** :&ensp;(`2`,)-`array_like`
: cropping between [a[0],b[0]]x[a[1],b[1]]

**`seeds`** :&ensp;(`n`,`2`)-`array_like`
: to be cropped seed points

**`radii`** :&ensp;`float` or (`n`,)-`array_like`, optional
: seed points will be iterpreted as cricles with a global or individual radii
##### Returns
**`res`** :&ensp;(`nx2`)-`array`
: cropped seed points


### Function `triangular_circle` <a name="fastpli.model.sandbox.seeds.triangular_circle"></a>


`def triangular_circle(radius, spacing, center=[0, 0], radii=0)`

Generated 2d triangular grid inside a circle.
##### Parameters
**`radius`** :&ensp;`float`
: radius of circle

**`spacing`** :&ensp;`float`
: distance between seed points

**`center`** :&ensp;(`2`,)-`array_like`
: center of circle

**`radii`** :&ensp;`float` or (`n`,)-`array_like`, optional
: seed points will be iterpreted as cricles with a global or individual radii
##### Returns
**`res`** :&ensp;(`nx2`)-`array`
: seed points


### Function `triangular_grid` <a name="fastpli.model.sandbox.seeds.triangular_grid"></a>


`def triangular_grid(a, b, spacing, center=False, sort=True, endpoint=True)`

Generated 2d triangular grid of seed points inside [0,a]x[0,b].
##### Parameters
**`a`**, **`b`** :&ensp;`float`
: length and height of grid [0,a]x[0,b]

**`spacing`** :&ensp;`float`
: distance between seed points

**`center`** :&ensp;`bool`, optional
: If false, the seed points will be inside [0,a]x[0,b], beginning at (0,0)
If true, the grid will be inside [-a/2,a/2]x[-b/2,b/2] with a seed point at (0,0)

**`sort`** :&ensp;`bool`, optional
: If true, the returning seed points are lexsorted along x,y

**`endpoint`** :&ensp;`bool`, optional
: If false, [0,a)x[0,b) or [-a/2,a/2)x[-b/2,b/2)
If true,[0,a]x[0,b] or [-a/2,a/2]x[-b/2,b/2]
##### Returns
**`res`** :&ensp;(`nx2`)-`array`
: seed points



# Module `fastpli.model.solver` <a name="fastpli.model.solver"></a>



## Sub-modules
* [fastpli.model.solver.solver](#fastpli.model.solver.solver)



# Module `fastpli.model.solver.solver` <a name="fastpli.model.solver.solver"></a>
Solver Class



## Classes

### Class `Solver` <a name="fastpli.model.solver.solver.Solver"></a>

`class Solver()`

Solver Class for solving collisions between fibers
__init__(self: fastpli.model.solver.__solver._Solver) -None


#### Ancestors (in MRO)
* [fastpli.model.solver.__solver._Solver](#fastpli.model.solver.__solver._Solver)
* [pybind11_builtins.pybind11_object](#pybind11_builtins.pybind11_object)


#### Instance variables

##### Variable `col_voi` <a name="fastpli.model.solver.solver.Solver.col_voi"></a>
get/set volume on witch the collision algorithm is applied

##### Variable `drag` <a name="fastpli.model.solver.solver.Solver.drag"></a>
drag value applied in each step, optional

##### Variable `fiber_bundles` <a name="fastpli.model.solver.solver.Solver.fiber_bundles"></a>
get/set fiber_bundles [[(,4)-array]]

##### Variable `obj_mean_length` <a name="fastpli.model.solver.solver.Solver.obj_mean_length"></a>
get/set mean value allowed for fiber segment

##### Variable `obj_min_radius` <a name="fastpli.model.solver.solver.Solver.obj_min_radius"></a>
get/set minimal circular radius allowed for fiber

##### Variable `omp_num_threads` <a name="fastpli.model.solver.solver.Solver.omp_num_threads"></a>
get/set number of omp threads

##### Variable `step_num` <a name="fastpli.model.solver.solver.Solver.step_num"></a>
drag value applied in each step, optional


#### Methods

##### Method `apply_boundary_conditions` <a name="fastpli.model.solver.solver.Solver.apply_boundary_conditions"></a>


`def apply_boundary_conditions(self, n_max=10)`

Applies boundary conditions for n_max steps without collision solving.

##### Method `draw_scene` <a name="fastpli.model.solver.solver.Solver.draw_scene"></a>


`def draw_scene(self)`

Draws model configuration in if OpenGl window can be created.

##### Method `get_dict` <a name="fastpli.model.solver.solver.Solver.get_dict"></a>


`def get_dict(self)`

Get all member variables which are properties

##### Method `load_h5` <a name="fastpli.model.solver.solver.Solver.load_h5"></a>


`def load_h5(self, h5f)`

Loads class members from hdf5 file.

##### Method `save_h5` <a name="fastpli.model.solver.solver.Solver.save_h5"></a>


`def save_h5(self, h5f, script=None)`

Saves class members in hdf5 file.

##### Method `save_parameter_h5` <a name="fastpli.model.solver.solver.Solver.save_parameter_h5"></a>


`def save_parameter_h5(self, h5f, script=None)`

Saves class members without fiber_bundles in hdf5 file.

##### Method `set_dict` <a name="fastpli.model.solver.solver.Solver.set_dict"></a>


`def set_dict(self, input)`

Set dictionary of variables to class members

##### Method `step` <a name="fastpli.model.solver.solver.Solver.step"></a>


`def step(self)`

Applies collision solving algorithm for one step
Returns True if solved


# Module `fastpli.objects` <a name="fastpli.objects"></a>



## Sub-modules
* [fastpli.objects.fiber](#fastpli.objects.fiber)
* [fastpli.objects.fiber_bundle](#fastpli.objects.fiber_bundle)
* [fastpli.objects.fiber_bundles](#fastpli.objects.fiber_bundles)



# Module `fastpli.objects.fiber` <a name="fastpli.objects.fiber"></a>
Methods for manipulation of fiber objects



## Functions

### Function `Rescale` <a name="fastpli.objects.fiber.Rescale"></a>


`def Rescale(fiber, scale, mod='all')`

Rescales fiber
##### Parameters
**`fiber`** :&ensp;(,`4`)-`array`
: fiber

**`scale`** :&ensp;`float`
: scale factor

**`mod`** :&ensp;`str`, optional
: 'all', 'points' or 'radii' will be scaled
##### Returns
**`res`** :&ensp;(,`4`)-`array`
: scaled fiber


### Function `Rotate` <a name="fastpli.objects.fiber.Rotate"></a>


`def Rotate(fiber, rot, offset=None)`

Rotates fiber around offset
##### Parameters
**`fiber`** :&ensp;(,`4`)-`array`
: fiber

**`rot`** :&ensp;(`3`,`3`)-`array_like`
: scale factor

**`offset`** :&ensp;`3d`-`array`-`array_like`, optional
: offset for rotation center
##### Returns
**`res`** :&ensp;(,`4`)-`array`
: rotated fiber


### Function `Translate` <a name="fastpli.objects.fiber.Translate"></a>


`def Translate(fiber, offset)`

Translates fiber
##### Parameters
**`fiber`** :&ensp;(,`4`)-`array`
: fiber

**`offset`** :&ensp;`3d`-`array`-`array_like`
: offset to translate
##### Returns
**`res`** :&ensp;(,`4`)-`array`
: translated fiber



# Module `fastpli.objects.fiber_bundle` <a name="fastpli.objects.fiber_bundle"></a>
Methods for manipulation of fiber_bundle objects



## Functions

### Function `Rescale` <a name="fastpli.objects.fiber_bundle.Rescale"></a>


`def Rescale(fiber_bundle, scale, mod='all')`

Rescales fiber_bundle
##### Parameters
**`fiber_bundle`** :&ensp;[(,`4`)-`array`, `...`]
: list of fibers

**`scale`** :&ensp;`float`
: scale factor

**`mod`** :&ensp;`str`, optional
: 'all', 'points' or 'radii' will be scaled
##### Returns
**`res`** :&ensp;[(,`4`)-`array`, `...`]
: scaled fiber_bundle


### Function `Rotate` <a name="fastpli.objects.fiber_bundle.Rotate"></a>


`def Rotate(fiber_bundle, rot, offset=None)`

Rotates fiber_bundle around offset
##### Parameters
**`fiber_bundle`** :&ensp;[(,`4`)-`array`, `...`]
: list of fibers

**`rot`** :&ensp;(`3`,`3`)-`array_like`
: scale factor

**`offset`** :&ensp;`3d`-`array`-`array_like`, optional
: offset for rotation center
##### Returns
**`res`** :&ensp;[(,`4`)-`array`, `...`]
: rotated fiber_bundle


### Function `Translate` <a name="fastpli.objects.fiber_bundle.Translate"></a>


`def Translate(fiber_bundle, offset)`

Translates fiber_bundle
##### Parameters
**`fiber_bundle`** :&ensp;[(,`4`)-`array`, `...`]
: list of fibers

**`offset`** :&ensp;`3d`-`array`-`array_like`
: offset to translate
##### Returns
**`res`** :&ensp;[(,`4`)-`array`, `...`]
: translated fiber_bundle



# Module `fastpli.objects.fiber_bundles` <a name="fastpli.objects.fiber_bundles"></a>
Methods for manipulation of fiber_bundles objects



## Functions

### Function `Cast` <a name="fastpli.objects.fiber_bundles.Cast"></a>


`def Cast(fiber_bundles)`

Cast objects into fiber_bundle object
##### Parameters
**`fiber_bundles`** :&ensp;[[(,`4`)-`array_like`, `...`]-`like`]-`like`
: list of fiber_bundle
##### Returns
**`res`** :&ensp;[[(,`4`)-`array`, `...`]]
: fiber_bundles


### Function `Rescale` <a name="fastpli.objects.fiber_bundles.Rescale"></a>


`def Rescale(fiber_bundles, scale, mod='all')`

Rescales fiber_bundles
##### Parameters
**`fiber_bundles`** :&ensp;[[(,`4`)-`array`, `...`]]
: list of fiber_bundle

**`scale`** :&ensp;`float`
: scale factor

**`mod`** :&ensp;`str`, optional
: 'all', 'points' or 'radii' will be scaled
##### Returns
**`res`** :&ensp;[[(,`4`)-`array`, `...`]]
: scaled fiber_bundles


### Function `Rotate` <a name="fastpli.objects.fiber_bundles.Rotate"></a>


`def Rotate(fiber_bundles, rot, offset=None)`

Rotates fiber_bundles around offset
##### Parameters
**`fiber_bundles`** :&ensp;[[(,`4`)-`array`, `...`]]
: list of fibers

**`rot`** :&ensp;(`3`,`3`)-`array_like`
: scale factor

**`offset`** :&ensp;`3d`-`array`-`array_like`, optional
: offset for rotation center
##### Returns
**`res`** :&ensp;[[(,`4`)-`array`, `...`]]
: rotated fiber_bundles


### Function `Translate` <a name="fastpli.objects.fiber_bundles.Translate"></a>


`def Translate(fiber_bundles, offset)`

Translates fiber_bundles
##### Parameters
**`fiber_bundles`** :&ensp;[[(,`4`)-`array`, `...`]]
: list of fibers

**`offset`** :&ensp;`3d`-`array`-`array_like`
: offset to translate
##### Returns
**`res`** :&ensp;[[(,`4`)-`array`, `...`]]
: translated fiber_bundles



# Module `fastpli.simulation` <a name="fastpli.simulation"></a>



## Sub-modules
* [fastpli.simulation.optic](#fastpli.simulation.optic)
* [fastpli.simulation.simpli](#fastpli.simulation.simpli)



# Module `fastpli.simulation.optic` <a name="fastpli.simulation.optic"></a>




## Functions

### Function `add_noise` <a name="fastpli.simulation.optic.add_noise"></a>


`def add_noise(image, gain, mask=None)`

Adds noise to a simulated ccd image according to the gain value
##### Parameters
**`image`** :&ensp;`ndarray`
: image data. Noise is only added to image values 0

**`gain`** :&ensp;`float`
: gain value for noise level

**`mask`** :&ensp;`ndarray`
: noise is only added to masked area
##### Returns
**`res`** :&ensp;`ndarray`
: &nbsp;


### Function `filter` <a name="fastpli.simulation.optic.filter"></a>


`def filter(image, sigma)`

Filters image with a 2d gaussian kernel
##### Parameters
**`image`** :&ensp;`ndarray`
: image data. Noise is only added to image values 0

**`sigma`** :&ensp;`float`
: variance of gauss kernel
##### Returns
**`res`** :&ensp;`ndarray`
: &nbsp;


### Function `filter2d` <a name="fastpli.simulation.optic.filter2d"></a>


`def filter2d(image, sigma)`

Filters image with a 2d gaussian kernel
##### Parameters
**`image`** :&ensp;`ndarray`
: image data. Noise is only added to image values 0

**`sigma`** :&ensp;`float`
: variance of gauss kernel
##### Returns
**`res`** :&ensp;`ndarray`
: &nbsp;
##### Hints
the 2d filter function can be faster then the 1d function.

### Function `filter_resample` <a name="fastpli.simulation.optic.filter_resample"></a>


`def filter_resample(image, sigma, scale)`

Applies resample then filter
##### Parameters
**`image`** :&ensp;`ndarray`
: image data. Noise is only added to image values 0

**`sigma`** :&ensp;`float`
: variance of gauss kernel

**`scale`** :&ensp;`float`
: scale value for image transformation
##### Returns
**`res`** :&ensp;`ndarray`
: &nbsp;


### Function `filter_resize` <a name="fastpli.simulation.optic.filter_resize"></a>


`def filter_resize(image, sigma, scale, order=1)`

Applies resize then filter
##### Parameters
**`image`** :&ensp;`ndarray`
: image data. Noise is only added to image values 0

**`sigma`** :&ensp;`float`
: variance of gauss kernel

**`scale`** :&ensp;`float`
: scale value for image transformation
##### Returns
**`res`** :&ensp;`ndarray`
: &nbsp;


### Function `resample` <a name="fastpli.simulation.optic.resample"></a>


`def resample(image, scale)`

Resamples image according to scale.
Resampling is done according to ccd pixels
##### Parameters
**`image`** :&ensp;`ndarray`
: image data. Noise is only added to image values 0

**`scale`** :&ensp;`float`
: scale value for image transformation
##### Returns
**`res`** :&ensp;`ndarray`
: &nbsp;


### Function `resize` <a name="fastpli.simulation.optic.resize"></a>


`def resize(image, scale, order=1)`

Resizes image according to scale
##### Parameters
**`image`** :&ensp;`ndarray`
: image data. Noise is only added to image values 0

**`sigma`** :&ensp;`float`
: variance of gauss kernel
##### Returns
**`res`** :&ensp;`ndarray`
: &nbsp;



# Module `fastpli.simulation.simpli` <a name="fastpli.simulation.simpli"></a>
Simpli Class



## Classes

### Class `Simpli` <a name="fastpli.simulation.simpli.Simpli"></a>

`class Simpli(mpi_comm=None)`

Simpli Class for simulating 3D-PLI images



#### Instance variables

##### Variable `cells_populations` <a name="fastpli.simulation.simpli.Simpli.cells_populations"></a>
set cells_populations: [[(,4)-array]]

##### Variable `cells_populations_properties` <a name="fastpli.simulation.simpli.Simpli.cells_populations_properties"></a>
set physical properties of fiber_bundles per fiber_bundle [(dn, mu)]:
[(float, float)]

##### Variable `debug` <a name="fastpli.simulation.simpli.Simpli.debug"></a>
set debug print: bool

##### Variable `dim` <a name="fastpli.simulation.simpli.Simpli.dim"></a>
dimension of volume in voxel: (3)-array

##### Variable `dim_origin` <a name="fastpli.simulation.simpli.Simpli.dim_origin"></a>
origin of volume in µm: (3)-array

##### Variable `fiber_bundles` <a name="fastpli.simulation.simpli.Simpli.fiber_bundles"></a>
set fiber_bundles: [[(,4)-array]]

##### Variable `fiber_bundles_properties` <a name="fastpli.simulation.simpli.Simpli.fiber_bundles_properties"></a>
set physical properties of fiber_bundles per fiber_bundle [(dn, mu)]:
[(float, float)]

##### Variable `filter_rotations` <a name="fastpli.simulation.simpli.Simpli.filter_rotations"></a>
list of filter rotation position in radiant: [float]

##### Variable `flip_z_beam` <a name="fastpli.simulation.simpli.Simpli.flip_z_beam"></a>
flip the direction of light along the z-axis e.g. PM: bool

##### Variable `interpolate` <a name="fastpli.simulation.simpli.Simpli.interpolate"></a>
(de)activate interpolation of vectors in simulation: bool

##### Variable `light_intensity` <a name="fastpli.simulation.simpli.Simpli.light_intensity"></a>
initial light intensity value in a.u.: float

##### Variable `omp_num_threads` <a name="fastpli.simulation.simpli.Simpli.omp_num_threads"></a>
get/set number of omp threads

##### Variable `optical_sigma` <a name="fastpli.simulation.simpli.Simpli.optical_sigma"></a>
optical sigma for applying a gaussian convolution to the image
after resizing in pixel_size: float

##### Variable `resolution` <a name="fastpli.simulation.simpli.Simpli.resolution"></a>
pixelsize of resulting optical image in µm: float

##### Variable `sensor_gain` <a name="fastpli.simulation.simpli.Simpli.sensor_gain"></a>
sensor gain value for calculating ccd camera noise in a.u.: float

##### Variable `step_size` <a name="fastpli.simulation.simpli.Simpli.step_size"></a>
step size for light in voxel: float

##### Variable `tilts` <a name="fastpli.simulation.simpli.Simpli.tilts"></a>
list of spherical tilting angles [[theta, phi], ...] in radiant:
[[float, float], ...]

##### Variable `tissue_refrection` <a name="fastpli.simulation.simpli.Simpli.tissue_refrection"></a>
tissue refractive index in a.u.: float

##### Variable `untilt_sensor_view` <a name="fastpli.simulation.simpli.Simpli.untilt_sensor_view"></a>
untilt the image by adapted initial light coordinates: bool
otherwise the image has to be untilted with an affine transformation

##### Variable `verbose` <a name="fastpli.simulation.simpli.Simpli.verbose"></a>
addiional information will be printed: bool

##### Variable `voxel_size` <a name="fastpli.simulation.simpli.Simpli.voxel_size"></a>
size of voxel in µm: float

##### Variable `wavelength` <a name="fastpli.simulation.simpli.Simpli.wavelength"></a>
wavelength of light in nm: float


#### Methods

##### Method `add_crop_tilt_halo` <a name="fastpli.simulation.simpli.Simpli.add_crop_tilt_halo"></a>


`def add_crop_tilt_halo(self)`

add number of necessary boundary voxel from tilted images

##### Method `apply_epa` <a name="fastpli.simulation.simpli.Simpli.apply_epa"></a>


`def apply_epa(self, input, mask=None)`

applies epa analysis to images
input = np.array(x,y,rho)

##### Method `apply_optic` <a name="fastpli.simulation.simpli.Simpli.apply_optic"></a>


`def apply_optic(self, input, shift=(0, 0), mp_pool=None)`

applies optical resample, convolution and noise to image
input: np.array(x,y(,rho))

##### Method `apply_optic_resample` <a name="fastpli.simulation.simpli.Simpli.apply_optic_resample"></a>


`def apply_optic_resample(self, input, shift=(0, 0), mp_pool=None)`

applies optical resample, convolution and noise to image
input: np.array(x,y(,rho))

##### Method `apply_rofl` <a name="fastpli.simulation.simpli.Simpli.apply_rofl"></a>


`def apply_rofl(self, input, mask=None, mp_pool=None, grad_mode=False)`

applies ROFL analysis to images
input = np.array(tilt,x,y,rho)

##### Method `apply_untilt` <a name="fastpli.simulation.simpli.Simpli.apply_untilt"></a>


`def apply_untilt(self, input, theta, phi, mode='nearest')`

applies optical untilt to image with affine transformation
only necessary if untilt_view = False
input: np.array(x,y(,rho))

##### Method `crop_tilt_pixel` <a name="fastpli.simulation.simpli.Simpli.crop_tilt_pixel"></a>


`def crop_tilt_pixel(self)`

crop affected boundary pixel from tilted images

##### Method `crop_tilt_voxel` <a name="fastpli.simulation.simpli.Simpli.crop_tilt_voxel"></a>


`def crop_tilt_voxel(self)`

get number of affected boundary voxel from tilted images

##### Method `generate_tissue` <a name="fastpli.simulation.simpli.Simpli.generate_tissue"></a>


`def generate_tissue(self, only_label=False, progress_bar=False)`

generating discret tissue for simulation

##### Method `get_dict` <a name="fastpli.simulation.simpli.Simpli.get_dict"></a>


`def get_dict(self)`

Get all member variables which are properties

##### Method `get_voi` <a name="fastpli.simulation.simpli.Simpli.get_voi"></a>


`def get_voi(self)`

get volume of interest

##### Method `memory_usage` <a name="fastpli.simulation.simpli.Simpli.memory_usage"></a>


`def memory_usage(self, unit='MB', item='all')`

print expected memory ussage

##### Method `rm_crop_tilt_halo` <a name="fastpli.simulation.simpli.Simpli.rm_crop_tilt_halo"></a>


`def rm_crop_tilt_halo(self, input)`

remove number of added boundary voxel from tilted images

##### Method `run_pipeline` <a name="fastpli.simulation.simpli.Simpli.run_pipeline"></a>


`def run_pipeline(self, h5f=None, script=None, save=['label_field', 'vector_field', 'data', 'optic', 'epa', 'mask', 'rofl'], crop_tilt=False, mp_pool=None)`

Automatic tissue generation and simulation pipeline with save options

##### Method `run_simulation` <a name="fastpli.simulation.simpli.Simpli.run_simulation"></a>


`def run_simulation(self, label_field, vec_field, tissue_properties, theta, phi)`

running simulation. Input from tissue_generation
label_field and vec_field will be passed by reference
theta, phi: tilting angle in radiant

##### Method `run_simulation_pipeline` <a name="fastpli.simulation.simpli.Simpli.run_simulation_pipeline"></a>


`def run_simulation_pipeline(self, label_field, vector_field, tissue_properties, h5f=None, save=['data', 'optic', 'epa', 'mask', 'rofl'], crop_tilt=False, mp_pool=None)`

Automatic pipeline for simulation and analysis with save options

##### Method `run_tissue_pipeline` <a name="fastpli.simulation.simpli.Simpli.run_tissue_pipeline"></a>


`def run_tissue_pipeline(self, h5f=None, script=None, save=['label_field', 'vector_field'])`

Automatic pipeline for tissue generation with save options

##### Method `save_mpi_array_as_h5` <a name="fastpli.simulation.simpli.Simpli.save_mpi_array_as_h5"></a>


`def save_mpi_array_as_h5(self, h5f, input, data_name, lock_dim=None)`

simpli can be seperated into different mpi processes.
This function provides a parallel hdf5 io to save data
inside the same h5-file.

##### Method `save_parameter_h5` <a name="fastpli.simulation.simpli.Simpli.save_parameter_h5"></a>


`def save_parameter_h5(self, h5f, script=None)`

Saves class members without fiber_bundles in hdf5 file.

##### Method `set_dict` <a name="fastpli.simulation.simpli.Simpli.set_dict"></a>


`def set_dict(self, input)`

Set dictionary of variables to class members

##### Method `set_voi` <a name="fastpli.simulation.simpli.Simpli.set_voi"></a>


`def set_voi(self, min, max)`

set volume of interest
min: [x_min, y_min, z_min]
max: [x_max, y_max, z_max]


# Module `fastpli.tools` <a name="fastpli.tools"></a>



## Sub-modules
* [fastpli.tools.helper](#fastpli.tools.helper)
* [fastpli.tools.rotation](#fastpli.tools.rotation)



# Module `fastpli.tools.helper` <a name="fastpli.tools.helper"></a>
misc methods for helping



## Functions

### Function `pip_freeze` <a name="fastpli.tools.helper.pip_freeze"></a>


`def pip_freeze()`

turns pip freeze into a string

### Function `version_file_name` <a name="fastpli.tools.helper.version_file_name"></a>


`def version_file_name(file_name)`

Versions file name with .v{i}. Returns new file name with latest i

### Function `version_path` <a name="fastpli.tools.helper.version_path"></a>


`def version_path(path, name)`

Versions folder name with .v{i}. Returns new path with latest i



# Module `fastpli.tools.rotation` <a name="fastpli.tools.rotation"></a>
Rotation operations



## Functions

### Function `a_on_b` <a name="fastpli.tools.rotation.a_on_b"></a>


`def a_on_b(a, b)`

return rotation matrix when rotating a on b: (3)-array, (3)-array -(3,3)-array

### Function `euler` <a name="fastpli.tools.rotation.euler"></a>


`def euler(psi, theta_, phi_)`

3d rotation with euler angles: float, float, float -(3,3)-array

### Function `phi` <a name="fastpli.tools.rotation.phi"></a>


`def phi(phi)`

3d rotation around z-axis: float -(3,3)-array

### Function `theta` <a name="fastpli.tools.rotation.theta"></a>


`def theta(theta)`

3d rotation around y-axis: float -(3,3)-array

### Function `theta_phi` <a name="fastpli.tools.rotation.theta_phi"></a>


`def theta_phi(theta_, phi_)`

3d rotation around (theta,phi)-axis: float, float -(3,3)-array

### Function `x` <a name="fastpli.tools.rotation.x"></a>


`def x(phi)`

3d rotation around x-axis: float -(3,3)-array

### Function `y` <a name="fastpli.tools.rotation.y"></a>


`def y(phi)`

3d rotation around y-axis: float -(3,3)-array

### Function `z` <a name="fastpli.tools.rotation.z"></a>


`def z(phi)`

3d rotation around z-axis: float -(3,3)-array

### Function `z_2d` <a name="fastpli.tools.rotation.z_2d"></a>


`def z_2d(phi)`

2d rotation around z-axis: float -(2,2)-array

### Function `zyz` <a name="fastpli.tools.rotation.zyz"></a>


`def zyz(alpha, beta, gamma)`

3d rotation around z-, y-, z-axis:
float, float, float -(3,3)-array



# Module `fastpli.version` <a name="fastpli.version"></a>
