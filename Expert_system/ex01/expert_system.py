import math
import sys


HEATING_STEP = 0.5
COOLING_STEP = 0.5
PASSIVE_STEP = 0.25


def move_toward(current, target, amount):
    if current < target:
        return min(current + amount, target)
    if current > target:
        return max(current - amount, target)
    return current


def main():
    if len(sys.argv) != 3:
        print("Usage: python expert_system.py <minimum_temperature> <maximum_temperature>", file=sys.stderr)
        return 1

    try:
        minimum = float(sys.argv[1])
        maximum = float(sys.argv[2])
    except ValueError:
        print("Error: thresholds must be numbers.", file=sys.stderr)
        return 1

    if not math.isfinite(minimum) or not math.isfinite(maximum) or minimum >= maximum:
        print("Error: thresholds must be finite and minimum must be below maximum.", file=sys.stderr)
        return 1

    indoor_temperature = None
    previous_action = "nothing"
    consecutive_action_steps = 0

    for line_number, line in enumerate(sys.stdin, start=1):
        value = line.strip()
        if not value:
            continue

        try:
            outdoor_temperature = float(value)
        except ValueError:
            print("Error: input line {} is not a temperature.".format(line_number), file=sys.stderr)
            continue

        if not math.isfinite(outdoor_temperature):
            print("Error: input line {} must be a finite temperature.".format(line_number), file=sys.stderr)
            continue

        if indoor_temperature is None:
            indoor_temperature = outdoor_temperature

        if indoor_temperature < minimum:
            action = "heating"
        elif indoor_temperature > maximum:
            action = "cooling"
        else:
            action = "nothing"

        if action == previous_action and action != "nothing":
            consecutive_action_steps += 1
        elif action != "nothing":
            consecutive_action_steps = 1
        else:
            consecutive_action_steps = 0

        if action == "heating":
            indoor_temperature += HEATING_STEP * consecutive_action_steps
        elif action == "cooling":
            indoor_temperature -= COOLING_STEP * consecutive_action_steps
        else:
            indoor_temperature = move_toward(
                indoor_temperature, outdoor_temperature, PASSIVE_STEP
            )

        print(
            "{:.2f} - {} - {:.2f}".format(
                outdoor_temperature, action, indoor_temperature
            )
        )
        sys.stdout.flush()
        previous_action = action

    return 0


if __name__ == "__main__":
    raise SystemExit(main())