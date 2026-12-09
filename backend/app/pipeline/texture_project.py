import numpy as np
import open3d as o3d
from PIL import Image
def make_camera(mesh, yaw_deg=0.0, fov_deg=30.0):
    lo, hi = mesh.bounds
    center = (lo + hi) / 2
    radius = np.linalg.norm(hi - lo) / 2
    dist = radius / np.sin(np.deg2rad(fov_deg / 2)) * 1.05
    yaw = np.deg2rad(yaw_deg)
    eye = center + np.array([np.sin(yaw), 0.0, np.cos(yaw)]) * dist
    return dict(eye=eye, center=center, up=np.array([0.0, 1.0, 0.0]), 
fov=fov_deg)
def render_depth(mesh, cam, size=512):
    mt = o3d.t.geometry.TriangleMesh()
    mt.vertex.positions = o3d.core.Tensor(np.asarray(mesh.vertices), 
o3d.core.float32)
    mt.triangle.indices = o3d.core.Tensor(np.asarray(mesh.faces), 
o3d.core.int32)
    scene = o3d.t.geometry.RaycastingScene()
    scene.add_triangles(mt)
    rays = scene.create_rays_pinhole(
        fov_deg=cam['fov'],
        center=o3d.core.Tensor(cam['center'], o3d.core.float32),
        eye=o3d.core.Tensor(cam['eye'], o3d.core.float32),
        up=o3d.core.Tensor(cam['up'], o3d.core.float32),
        width_px=size, height_px=size)
    t = scene.cast_rays(rays)['t_hit'].numpy()
    hit = np.isfinite(t)
  depth = np.zeros_like(t)
if hit.any():
near, far = t[hit].min(), t[hit].max()
depth[hit] = 0.15 + 0.85 * (1.0 - (t[hit] - near) / max(far - near, 
1e-6))
return Image.fromarray((depth * 255).astype(np.uint8)).convert('RGB'), t

def project(points, cam):
f = cam['center'] - cam['eye']
f = f / np.linalg.norm(f)
r = np.cross(f, cam['up'])
r = r / np.linalg.norm(r)
u = np.cross(r, f)
rel = points - cam['eye']
x, y, z = rel @ r, rel @ u, rel @ f
t = np.tan(np.deg2rad(cam['fov']) / 2)
px = (x / z / t + 1) / 2          
py = 1 - (y / z / t + 1) / 2      
return px, py, z
