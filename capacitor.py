from ex0 import Creature
import ex1.folder.package as ex1


def test_capabilities(creature: Creature) -> None:
    print(creature.describe())
    print(creature.attack())
    if isinstance(creature, ex1.HealCapability):
        print(creature.heal())
    elif isinstance(creature, ex1.TransformCapability):
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())
    else:
        print("Unknown type")


if __name__ == "__main__":
    print("Testing Creature with healing capability")
    print(" base:")
    heal_factory = ex1.HealingCreatureFactory()
    sprout = heal_factory.create_base()
    test_capabilities(sprout)
    print(" evolved:")
    bloom = heal_factory.create_evolved()
    test_capabilities(bloom)
    print("\nTesting Creature with transform capability")
    print(" base:")
    transform_factory = ex1.TransformCreatureFactory()
    shift = transform_factory.create_base()
    test_capabilities(shift)
    print(" evolved:")
    morph = transform_factory.create_evolved()
    test_capabilities(morph)
