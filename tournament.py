from typing import Sequence
import ex2
import ex0
import ex1


def battle(opponents: Sequence[tuple[ex0.CreatureFactory,
                                     ex2.BattleStrategy]]
           ) -> None:
    print("*** Tournament ***")
    opponents_len = len(opponents)
    print(f"{opponents_len} opponents involved")
    try:
        for i in range(opponents_len):
            factory1, strat1 = opponents[i]
            for factory2, strat2 in opponents[i + 1:]:
                creature1 = factory1.create_base()
                creature2 = factory2.create_base()
                print()
                print("* Battle *")
                print(creature1.describe())
                print(" vs.")
                print(creature2.describe())
                print(" now fight!")
                strat1.act(creature1)
                strat2.act(creature2)
    except ex2.BattleStrategyException as ex:
        print(f"Battle error, aborting tournament: {ex}")


if __name__ == "__main__":
    flame_factory = ex0.FlameFactory()
    aqua_factory = ex0.AquaFactory()
    heal_factory = ex1.HealingCreatureFactory()
    transform_factory = ex1.TransformCreatureFactory()
    normal = ex2.NormalStrategy()
    aggressive = ex2.AggressiveStrategy()
    defensive = ex2.DefensiveStrategy()

    print("Tournament 0 (basic)")
    print(" [ (Flameling+Normal), (Healing+Defensive) ]")
    basic = [(flame_factory, normal), (heal_factory, defensive)]
    battle(basic)

    print()
    error = [(flame_factory, aggressive), (heal_factory, defensive)]
    print("Tournament 1 (error)")
    print(" [ (Flameling+Aggressive), (Healing+Defensive) ]")
    battle(error)

    print()
    mult = [(aqua_factory, normal),
            (heal_factory, defensive),
            (transform_factory, aggressive)
            ]
    print("Tournament 2 (multiple)")
    t = " [ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]"
    print(t)
    battle(mult)
