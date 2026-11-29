def decimate(mesh, target_faces=10000):
  if len(mesh.faces) <= target_faces:
    return mesh
  return mesh.simplify_quadric_decimation(face_count=target_faces)
