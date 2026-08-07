class Fighter:
    def __init__(self, base, model_path, pos, name="Luffy"):
        self.base = base
        self.name = name

        self.actor = Actor(model_path, {
            "idle": "models/idle_anim",
            "punch": "models/punch_anim"
        })
        self.actor.reparentTo(base.render)
        self.actor.setPos(pos)
        self.actor.setColor(1, 1, 1, 1)
        self.actor.loop("idle")

        self.base_attack = 10
        self.base_speed = 10
        self.transformed_attack = 25
        self.transformed_speed = 18

        self.is_transformed = False

        c_node = CollisionNode(f"{name}_cnode")
        c_node.addSolid(CollisionSphere(0, 0, 1, 1.5))
        self.c_node_path = self.actor.attachNewNode(c_node)

    def move(self, dx, dy):
        pos = self.actor.getPos()
        self.actor.setPos(pos + Vec3(dx, dy, 0))

    def attack(self, target):
        self.actor.play("punch")
        print(f"{self.name} attacks {target.name}")

    def transform(self):
        self.is_transformed = not self.is_transformed
        print(f"{self.name} transformed: {self.is_transformed}")
