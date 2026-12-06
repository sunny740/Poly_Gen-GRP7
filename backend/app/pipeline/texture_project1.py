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
  # 0 to 1, left to right
  # 0 to 1, top to bottom
  return px, py, z
