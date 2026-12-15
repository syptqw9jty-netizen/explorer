"""Blender 4.3: bake geometric ambient occlusion into a second UV channel."""
import bpy,sys,math,json,time
from pathlib import Path
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT
names=sys.argv[sys.argv.index('--')+1:] if '--'in sys.argv else ['aussen', 'rueckfassaden', 'fenster_hof', 'fenster_rueck', 'werkdetails', 'dach', 'hof', 'portal', 'plastik', 'gitter', 'baumreihe', 'fluegel', 'erdgeschoss', 'erstes_og', 'zweites_og', 'anschluesse', 'figuren_mitte', 'figuren_turm', 'stifter', 'madonna', 'hofdetails']
for name in names:
 start=time.time();bpy.ops.wm.read_factory_settings(use_empty=True)
 scene=bpy.context.scene;scene.render.engine='CYCLES';scene.cycles.samples=16
 scene.cycles.device='CPU';scene.render.bake.margin=5;scene.render.bake.use_clear=True
 scene.world=bpy.data.worlds.new('Neutral');scene.world.use_nodes=True
 scene.world.node_tree.nodes.get('Background').inputs['Color'].default_value=(1,1,1,1)
 scene.world.node_tree.nodes.get('Background').inputs['Strength'].default_value=1
 scene.view_settings.view_transform='Standard';scene.view_settings.look='None';scene.view_settings.exposure=0;scene.view_settings.gamma=1
 bpy.ops.import_scene.gltf(filepath=str(OUT/f'{name}_roh.glb'),merge_vertices=True)
 targets=[o for o in scene.objects if o.type=='MESH']
 for o in targets:o.select_set(True)
 bpy.context.view_layer.objects.active=targets[0]
 if len(targets)>1:bpy.ops.object.join()
 target=bpy.context.view_layer.objects.active;target.name='TH_'+name
 # Merge coincident vertices so the AO atlas can use coplanar connected surfaces.
 bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=.00005)
 bpy.ops.object.mode_set(mode='OBJECT')
 # Preserve hard architectural normals after welding; otherwise an imported custom
 # normal field can interpolate across a formerly disconnected wall-box corner.
 bpy.context.view_layer.objects.active=target
 if target.data.has_custom_normals:
  bpy.ops.mesh.customdata_custom_splitnormals_clear()
 for poly in target.data.polygons:poly.use_smooth=False
 if name in ['dach','plastik','baumreihe','figuren_mitte','figuren_turm','stifter','madonna']:bpy.ops.object.shade_smooth_by_angle(angle=math.radians(49 if name in ["plastik","figuren_mitte","figuren_turm","stifter","madonna"] else 35))
 target.data.uv_layers.new(name='AO');target.data.uv_layers.active_index=len(target.data.uv_layers)-1
 bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT')
 bpy.ops.uv.smart_project(angle_limit=math.radians(67),island_margin=.003,area_weight=.7,correct_aspect=True)
 bpy.ops.object.mode_set(mode='OBJECT')
 for uv in target.data.uv_layers:uv.active_render=uv.name=='UVMap'
 # Opaque neighbouring shell is present for interior corner/contact shadows but not exported.
 context=[]
 if name in ['stifter','figuren_mitte','figuren_turm','anschluesse','madonna','hofdetails','erdgeschoss','erstes_og','zweites_og','fenster_hof','fenster_rueck','portal','plastik','werkdetails','fluegel','hof','aussen','rueckfassaden']:
  before=set(scene.objects)
  for other in {'stifter':['portal','aussen'],'madonna':['hof'],'hofdetails':['hof','gitter'],'anschluesse':['aussen','rueckfassaden','dach'],'aussen':['anschluesse','figuren_turm','figuren_mitte','fenster_hof','werkdetails','portal','plastik','dach'],'rueckfassaden':['fenster_rueck','werkdetails','dach'],'hof':['hofdetails','madonna','aussen','portal','gitter'],'fluegel':['portal','aussen'],'plastik':['portal','aussen'],'fenster_rueck':['rueckfassaden']}.get(name,['aussen']):
   bpy.ops.import_scene.gltf(filepath=str(OUT/f'{other}_roh.glb'),merge_vertices=True)
  context=[o for o in scene.objects if o not in before]
  for o in context:o.name='CONTEXT_'+o.name
 size=2048 if name not in['gitter','baumreihe','fluegel']else 1024
 im=bpy.data.images.new('TH_'+name+'_AO',width=size,height=size,alpha=False,float_buffer=False)
 im.colorspace_settings.name='Non-Color'
 for mat in target.data.materials:
  if not mat:continue
  nodes=mat.node_tree.nodes;node=nodes.new('ShaderNodeTexImage');node.image=im;node.name='BakeTarget';nodes.active=node
 bpy.ops.object.select_all(action='DESELECT');target.select_set(True);bpy.context.view_layer.objects.active=target
 target.data.uv_layers.active=target.data.uv_layers['AO']
 # Short finite AO rays preserve a bright hall while capturing reveals and furniture contacts.
 for mat in target.data.materials:
  if not mat:continue
  pass
 scene.world.color=(1,1,1);scene.cycles.samples=12
 scene.world.light_settings.distance=1.5 if hasattr(scene.world,'light_settings')else 1.5
 bpy.ops.object.bake(type='AO')
 scene.render.image_settings.file_format='JPEG';scene.render.image_settings.color_mode='RGB';scene.render.image_settings.quality=93
 ao_path=OUT/'texturen'/f'{name}_ao.jpg';im.save_render(str(ao_path),scene=scene)
 image=bpy.data.images.load(str(ao_path),check_existing=False);image.colorspace_settings.name='Non-Color'
 ng=bpy.data.node_groups.new('glTF Material Output','ShaderNodeTree');ng.interface.new_socket(name='Occlusion',in_out='INPUT',socket_type='NodeSocketFloat')
 for mat in target.data.materials:
  if not mat:continue
  tree=mat.node_tree;uv=tree.nodes.new('ShaderNodeUVMap');uv.uv_map='AO'
  tex=tree.nodes.new('ShaderNodeTexImage');tex.image=image;tree.links.new(uv.outputs['UV'],tex.inputs['Vector'])
  group=tree.nodes.new('ShaderNodeGroup');group.node_tree=ng;tree.links.new(tex.outputs['Color'],group.inputs['Occlusion'])
 for o in context:bpy.data.objects.remove(o,do_unlink=True)
 bpy.ops.object.select_all(action='DESELECT');target.select_set(True);bpy.context.view_layer.objects.active=target
 bpy.ops.export_scene.gltf(filepath=str(OUT/f'{name}.glb'),export_format='GLB',use_selection=True,export_extras=True,export_yup=True,export_materials='EXPORT',export_image_format='JPEG',export_jpeg_quality=90)
 print('AO_DONE',name,round(time.time()-start,1),flush=True)
