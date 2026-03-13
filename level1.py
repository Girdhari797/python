from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
from ursina import raycast, Vec3

Sky()

def start_level():
    
    text = Text ("Welcome to the Minecraft : Tasks Version!!!\n You have to collect a star for your first win!\nYou can go through the walls of the house", origin=(0,0), scale=2, color=color.black, background=True)
    destroy(text, delay=5)

    ground = Entity(
        model='quad',
        scale=1000,
        rotation_x=90,
        position=(0, -5, 0),
        texture='grass',
        collider='box'
    )

    house = Entity (
        model='house.glb',
        scale=100,
        position=(0, 10, 14),
        collider='mesh'
    )
    
    island = Entity (
        model='island.glb',
        scale=80,
        position=(0, 15, 100),
        collider='mesh'
    )
        
    island.forward * 1 * time.dt
    if island.x == 60 and island.x == -60:
        island.rotation_y * time.dt
        island.forward * 1 * time.dt

    #line1 of minecraft cubes
        
    mine_cube1 = Entity(
        model='cube',
        scale=(2.5, 2.5, 2.5),
        position=(-50, -3, 2),
        texture='block.png',
        collider='box'
    )

    mine_cube2 = Entity (
        model='cube',
        scale=(2.5, 2.5, 2.5),
        position=(-47.5, -3, 2),
        texture='block.png',
        collider='box'
    )

    mine_cube3 = Entity(
        model='cube',
        scale=(2.5, 2.5, 2.5),
        position=(-52.5, -3, 2),
        texture='block.png',
        collider='box'
    )

    mine_cube4 = Entity(
        model='cube',
        scale=(2.5, 2.5, 2.5),
        position=(-55, -3, 2),
        texture='block.png',
        collider='box'
    )

    #line2 of minecraft cubes

    mine_cube5 = Entity(
        model='cube',
        scale=(2.5, 2.5, 2.5),
        position=(-53.75, -0.5, 2),
        texture='block.png',
        collider='box'
    )

    mine_cube6 = Entity(
        model='cube',
        scale=(2.5, 2.5, 2.5),
        position=(-51.25, -0.5, 2),
        texture='block.png',
        collider='box'
    )

    mine_cube7 = Entity(
        model='cube',
        scale=(2.5, 2.5, 2.5),
        position=(-48.75, -0.5, 2),
        texture='block.png',
        collider='box'
    )

    #line3 of minecraft cubes

    mine_cube8 = Entity(
        model='cube',
        scale=(2.5, 2.5, 2.5),
        position=(-50, 2, 2),
        texture='block.png',
        collider='box'
    )

    mine_cube9 = Entity(
        model='cube',
        scale=(2.5, 2.5, 2.5),
        position=(-52.5, 2, 2),
        texture='block.png',
        collider='box'
    )

    #line4 of minecraft cubes

    mine_cube10 = Entity(
        model='cube',
        scale=(2.5, 2.5, 2.5),
        position=(-51.25, 4.5, 2),
        texture='block.png',
        collider='box'
    )

    star = Entity(
        model='star.glb',
        scale=10,
        position=(-51.25, 7.5, 4),
        collider="mesh"
    )
                    
    player = FirstPersonController(position=(0, 2, -10), speed=30)
    player.jump_height = 3.5


    def update():
        if player.y < -6:
            player.position = (0, 2, 0)
            cube.level -= 1

    def input(key):
        if key == "escape":
            quit()
        
        if key == "right mouse down":
            
            if mouse.hovered_entity == star:
                destroy(star)
                Text("You Win!!", origin=(0,0), scale=3, color=color.black, background=True)
                return
                
            elif mouse.hovered_entity and mouse.hovered_entity != ground and mouse.hovered_entity != star and mouse.hovered_entity != house:
                destroy(mouse.hovered_entity)
                

        if key == "left mouse down":
            hit_info = raycast(camera.world_position, camera.forward, distance=100, ignore=[player])
            if hit_info.hit:
                hit_pos = hit_info.entity.position + hit_info.normal * 5 
                new_cube = Entity(
                    model='cube',
                    scale=(2.5, 2.5, 2.5),
                    position=Vec3(round(hit_pos.x/5)*5, round(hit_pos.y/5)*5, round(hit_pos.z/5)*5),
                    texture='stone.jpg',
                    collider='mesh'
                )
