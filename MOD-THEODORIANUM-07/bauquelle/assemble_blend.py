import bpy,math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT
bpy.ops.wm.read_factory_settings(use_empty=True)
for name in ['kamplicht','stuetzmauer','unterbau','gehsteig','kampfahrbahn','aussen','rueckfassaden','fenster_hof','fenster_rueck','werkdetails','erdgeschoss','erstes_og','zweites_og','treppen','dach','hof','portal','plastik','gitter','baumreihe','fluegel','anschluesse', 'figuren_mitte', 'figuren_turm', 'stifter', 'madonna', 'hofdetails','nebenbauten']:
 before=set(bpy.data.objects)
 bpy.ops.import_scene.gltf(filepath=str(OUT/f'{name}.glb'),merge_vertices=True)
 col=bpy.data.collections.new('TH_'+name);bpy.context.scene.collection.children.link(col)
 for ob in set(bpy.data.objects)-before:
  for old in list(ob.users_collection):old.objects.unlink(ob)
  col.objects.link(ob)
  ob['historischer_Status']='Modellvorschlag 1933, Maße in karte.json und hoehenprofil.json'
 if name=='nebenbauten':col.hide_viewport=True;col.hide_render=True
scene=bpy.context.scene;scene.unit_settings.system='METRIC';scene.unit_settings.scale_length=1
world=bpy.data.worlds.new('Tageslicht');world.use_nodes=True;world.node_tree.nodes['Background'].inputs['Color'].default_value=(.60,.67,.73,1);world.node_tree.nodes['Background'].inputs['Strength'].default_value=.7;scene.world=world
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.region_3d.view_distance=95
  area.spaces.active.shading.type='MATERIAL'
# The Blender scene slider only drives the material pass, no additional lights in the asset.
scene['Abend']=1.0
scene.id_properties_ui('Abend').update(min=0.,max=1.,description='0 Tag · 1 Abend. Steuert die sieben Fenster und die Mastleuchten.')
for m in bpy.data.materials:
 if not m.name.startswith('K07_') or not m.use_nodes or 'abend_emissive_linear' not in m:continue
 p=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
 if not p:continue
 v=list(m['abend_emissive_linear'])
 color=p.inputs.get('Emission Color');strength=p.inputs.get('Emission Strength')
 if color is None or strength is None:continue
 if color.is_linked:
  # Recover the explicit emission tint if Blender factored a zero into the source texture.
  link=color.links[0]
  images=[x for x in m.node_tree.nodes if x.type=='TEX_IMAGE' and x.image and 'Emission' in x.image.name]
  if images:
   mix=m.node_tree.nodes.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1.
   mix.inputs[2].default_value=(*v,1.);mix.location=(p.location.x-240,p.location.y-840)
   m.node_tree.links.new(images[0].outputs[0],mix.inputs[1]);m.node_tree.links.new(mix.outputs[0],color)
 else: color.default_value=(*v,1.)
 f=strength.driver_add('default_value').driver
 a=f.variables.new();a.name='licht';a.targets[0].id_type='SCENE';a.targets[0].id=scene;a.targets[0].data_path='["Abend"]'
 f.expression='2.2*licht'
print('ABEND',[(m.name,'abend_emissive_linear' in m) for m in bpy.data.materials if m.name.startswith('K07_')])
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'Theodorianum_1933_07.blend'),compress=True)
