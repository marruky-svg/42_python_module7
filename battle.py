import ex0.factory as f
import ex0.creature as c


def factory_tester(factory: f.CreatureFactory) -> None:
    print("Testing factory")

    base = factory.create_base()
    evolved = factory.create_evolved()

    for label, creature in [("base", base), ("evolved", evolved)]:
        if not isinstance(creature, c.Creature):
            raise TypeError(f"{label} isn't a creature")
        print(creature.describe())
        print(creature.attack())


def battle(flame: f.CreatureFactory, aqua: f.CreatureFactory) -> None:
    print("Testing battle")
    flame_base = flame.create_base()
    aqua_base = aqua.create_base()

    print(flame_base.describe())
    print(" vs.")
    print(aqua_base.describe())
    print(" fight!")
    print(flame_base.attack())
    print(aqua_base.attack())


if __name__ == "__main__":
    try:
        flame = f.FlameFactory()
        factory_tester(flame)
    except TypeError as ex:
        print(ex)
    print()
    try:
        aqua = f.AquaFactory()
        factory_tester(aqua)
    except TypeError as ex:
        print(ex)
    print()
    battle(flame, aqua)
