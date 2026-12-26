import json,urllib.request,os,sys
from concurrent.futures import ThreadPoolExecutor as TP
H={'User-Agent':'texture-fetch/1.0'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=90).read()
def g(u): return json.loads(get(u))
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib')
def model(n,res='1k'):
    d=f'{R}/models/{n}';os.makedirs(d+'/textures',exist_ok=True);f=g('https://api.polyhaven.com/files/'+n)['gltf'];f=f.get(res) or list(f.values())[0];f=f['gltf']
    open(d+'/m.gltf','wb').write(get(f['url']))
    for k,v in f['include'].items():
        os.makedirs(os.path.dirname(d+'/'+k),exist_ok=True)
        open(d+'/'+k,'wb').write(get(v['url']))
    return n
def texs(n,res='1k'):
    f=g('https://api.polyhaven.com/files/'+n);d=f'{R}/tex';os.makedirs(d,exist_ok=True)
    for k,s in(('Diffuse','d'),('nor_gl','n'),('arm','r')):
        if k in f: open(f'{d}/{n}_{s}.jpg','wb').write(get(f[k][res]['jpg']['url']))
    return n
def hdri(n):
    f=g('https://api.polyhaven.com/files/'+n);os.makedirs(R+'/hdri',exist_ok=True);open(f'{R}/hdri/{n}.hdr','wb').write(get(f['hdri']['1k']['hdr']['url']));return n
def run(fn,l):
    def s(n):
        try: fn(n)
        except Exception as e: print('fail',n,e)
    with TP(8) as p:list(p.map(s,l))
if __name__=='__main__':
    run(texs,'concrete_floor concrete_floor_02 hangar_concrete_floor terrazzo_tiles marble_01 dirty_carpet poly_wool_herringbone linoleum_brown laminate_floor_02 wood_floor rubber_tiles floor_tiles_06 floor_tiles_08 large_floor_tiles_02 interior_tiles long_white_tiles square_tiled_wall white_plaster_02 painted_plaster_wall plastered_wall_04 beige_wall_001 brick_wall_10 asphalt_02 clean_asphalt concrete_pavement white_stucco cotton_jersey denim_fabric metal_plate granite_tile oak_veneer_01 ceiling_interior wool_boucle fabric_leather_01 garage_floor white_bricks bi_stretch'.split())
    run(model,'WetFloorSign_01 all_purpose_cleaner bleach_bottle CoffeeCart_01 classic_laptop clipboard cardboard_box_01 metal_office_desk metal_trash_can trashbag plastic_broom dustpan SchoolChair_01 SchoolDesk_01 potted_plant_01 potted_plant_02 potted_plant_04 pachira_aquatica_01 calathea_orbifolia_01 sofa_02 sofa_03 modern_arm_chair_01 modern_coffee_table_01 steel_frame_shelves_01 steel_frame_shelves_03 multi_cleaner_bottle multi_cleaner_5_litre cleaner_tin_01 hand_truck modular_airduct_rectangular_01 mounted_fluorescent_lights spray_paint_bottles wall_clock binder_notebook office_notepads stationery_supplies desk_lamp_arm_01 drawer_cabinet fire_alarm korean_fire_extinguisher_01 hanging_picture_frame_01 fancy_picture_frame_01 medical_box wheelchair_01 rubber_boots garden_gloves_01 plunger jug_01 industrial_storage_cart metal_stool_01 dining_chair_02 round_wooden_table_01 electric_stove tool_cart magnifying_glass_01 planter_box_01 street_lamp_01 dining_table plastic_crate_01 book_encyclopedia_set_01 television_02 ladder_sectioned_01'.split())
    run(hdri,'large_corridor lythwood_room hospital_room entrance_hall empty_warehouse_01 gym_entrance kiara_interior brown_photostudio_02 ferndale_studio_06 hotel_room comfy_cafe'.split())
